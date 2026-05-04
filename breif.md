# **Advanced API Architecture & Concurrency**

## **High-Concurrency Flash Sale API**

### **Overview**

In this project I built a highly concurrent, production-ready backend system. The story is I've been commissioned by a high-profile e-commerce platform to design the backend for their "Flash Drops."

During a Flash Drop, thousands of users will attempt to purchase a highly limited item (e.g., 50 units) at the exact same second. The API must handle this traffic surge without crashing, never oversell inventory, process background workflows, and provide real-time updates to connected clients.

### **2. Learning Objectives**

By successfully completing this assignment, I will demonstrate mastery of:

- Asynchronous I/O and event loop management in FastAPI.
- Advanced Dependency Injection for resource management (Auth, DB, Cache).
- Mitigating database race conditions using locking mechanisms.
- Implementing WebSockets for real-time bidirectional communication.
- Offloading non-blocking workflows to Background Tasks.

---

### **3. System Architecture & Tech Stack**

- **Web Framework:** FastAPI (Python)
- **Primary Database:** PostgreSQL via SQLAlchemy (Async).
- **In-Memory Datastore / Cache:** Redis.
- **Testing:** `pytest` with `httpx`.
- **Deployment Simulation:** Docker & Docker Compose.

---

### **4. Data Models & Schema**

The relational database must implement the following core entities. I will add fields as necessary, but these are the strict requirements:

**`User` Table**

- `id`: UUID (Primary Key)

- `username`: String (Unique)

- `email`: String (Unique)

- `hashed_password`: String

- `role`: Enum (`admin`, `user`)

**`Product` Table**

- `id`: UUID (Primary Key)

- `name`: String

- `description`: Text

- `price`: Decimal/Float

- `available_stock`: Integer (Must never drop below 0)

- `sale_start_time`: DateTime (UTC)

**`Order` Table**

- `id`: UUID (Primary Key)

- `user_id`: UUID (Foreign Key -> User.id)

- `product_id`: UUID (Foreign Key -> Product.id)

- `status`: Enum (`pending`, `completed`, `failed`)

- `created_at`: DateTime (UTC)

---

### **5. API Route Specifications**

I'll utilize FastAPI's routing mechanisms (`APIRouter`) to keep your code modular.

| **HTTP Method** | **Route**                       | **Description**                                 | **Access Level**   |
| --------------- | ------------------------------- | ----------------------------------------------- | ------------------ |
| **POST**        | `/api/v1/auth/register`         | Registers a new user.                           | Public             |
| **POST**        | `/api/v1/auth/token`            | Authenticates user and returns a JWT.           | Public             |
| **POST**        | `/api/v1/admin/products`        | Creates a new flash sale product.               | Admin Only         |
| **GET**         | `/api/v1/products`              | Lists active and upcoming products.             | Public             |
| **GET**         | `/api/v1/products/{id}`         | Returns details and current stock of a product. | Public             |
| **POST**        | `/api/v1/checkout/{product_id}` | Processes a purchase of 1 unit.                 | Authenticated User |
| **WS**          | `/ws/inventory/{product_id}`    | WebSocket connection for live stock updates.    | Public             |

---

### **6. Core Functional Requirements**

#### **A. Dependency Injection**

I'll leverage FastAPI's Dependency Injection system to provide:

1. Async database sessions.

2. Redis connection pools.

3. The `current_user` object (extracted and verified from the JWT).

#### **B. The Checkout Mechanics & Race Conditions (The Crux)**

The `/checkout/{product_id}` endpoint is the most critical part of this assignment.

- **Validation:** It must reject requests if the `sale_start_time` has not yet occurred.

- **Caching:** It must utilize Redis to check and decrement stock in memory _before_ hitting the relational database to prevent DB bottlenecks.

- **Concurrency Control:** You must implement a strategy (e.g., Pessimistic Locking via `SELECT ... FOR UPDATE` or Optimistic Locking) in your primary database to guarantee that parallel transactions do not result in a negative `available_stock`.

#### **C. Real-Time WebSockets**

When a successful purchase occurs, the system must immediately broadcast the new `available_stock` integer to all clients connected to the `/ws/inventory/{product_id}` WebSocket endpoint.

#### **D. Background Tasks**

Upon successful creation of an `Order` in the database, the API should return a `201 Created` HTTP response immediately. The system must then use FastAPI's `BackgroundTasks` to simulate sending an order confirmation email (a simple `time.sleep(2)` and a print statement to the console is sufficient for the simulation).

#### **E. Exception Handling**

Implement global exception handlers. If a user attempts to buy a sold-out item, do not return a raw `500 Internal Server Error`. Catch the specific domain error and return a properly formatted JSON response with a `400 Bad Request` or `409 Conflict` status code.

---

### **7. Deliverables**

1. **Source Code:** Well-structured FastAPI application following domain-driven design principles.
2. **`docker-compose.yml`:** A single command (`docker-compose up`) must spin up your API, the PostgreSQL database, and the Redis instance.
3. **Test Suite:** A `pytest` suite that specifically includes a concurrency test (e.g., using `asyncio.gather` to fire 100 simultaneous checkout requests for an item with a stock of 10) to mathematically prove your race condition mitigation works.