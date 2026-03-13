## **Super Clean Code Guidelines for AI IDEs**

These guidelines are designed to optimize code quality, security, and project efficiency, leveraging the capabilities of AI IDEs and code generation tools while adhering to the core philosophy that **code is read far more often than it is written**.

## **Core Philosophy**

* Code is read far more often than it is written.  
* **Optimize for the reader**. Every line of code should be justifiable and contribute to a clear, understandable whole.  
* When modifying existing code, always improve the overall quality, clarity, and structure.

## **General Rules and Mindset**

### **Simplicity and Purpose (Crucial for AI Guidance)**

* **Always select the simplest possible solution** that correctly solves the problem.  
* **Avoid unnecessary complexity** in logic, structure, or dependencies.  
* **Do not create or suggest code that is not strictly needed** for the project's current purpose. Avoid placeholder logic, future-proofing that adds complexity, or features not explicitly requested.  
* Liberally split up code into different files and modules or modularize the structure of the project to **maximize readability**.  
* When fixing bugs, identify and address the underlying **root cause, not just symptoms**.

### **Coding Standards**

* Follow established language-specific and project-specific coding conventions.  
* Maintain **absolute consistency** in naming, formatting, and architectural patterns.  
* Minimize cognitive load—code should be understood quickly without deep mental "stack tracing".

## **Secure Coding Principles (Crucial for AI-Assisted Development) 🔒**

These principles ensure that code generated or assisted by AI models adheres to the highest standards of defense against common cyber threats, focusing on proactive security-by-design.

### **Handling Sensitive Data and Secrets**

* **Never hardcode secrets, credentials, or keys** (API keys, database passwords, tokens) directly into the source code.  
* Use secure configuration management (e.g., environment variables, dedicated secret management services, cloud secrets managers) to inject secrets at runtime.  
* **Avoid sensitive data leakage in logs and errors.** Logging should never capture PII (Personally Identifiable Information), secrets, or sensitive session information.  
* Implement data protection **in transit** (mandatory use of TLS/SSL/HTTPS for all communications) and **at rest** (encryption for databases and stored files).

### **Input Validation and Output Encoding (Defense against Injection)**

* **Sanitize and validate all external inputs** (user forms, API payloads, file uploads, environment variables) to rigorously enforce expected format, type, and length. Reject invalid input entirely (Fail-Fast).  
* Use parameterized queries (prepared statements) for all database interactions to prevent **SQL Injection**.  
* Use libraries or functions specifically designed for **Output Encoding** (e.g., HTML entity encoding, URL encoding) before rendering data to the user interface to prevent **XSS (Cross-Site Scripting)**.

### **Authentication, Authorization, and Session Management**

* Follow the **principle of least privilege (PoLP)**: Every user, process, and system component must have only the minimum access rights necessary to perform its job.  
* Implement **strong, modern authentication mechanisms** (e.g., multi-factor authentication, strong password hashing algorithms like Argon2 or bcrypt).  
* Ensure **robust session management**: Use secure, short-lived tokens, enforce session inactivity timeouts, invalidate sessions upon logout, and use secure cookie flags (HttpOnly, Secure, SameSite).

### **Dependency and Build Management**

* Only use well-maintained, reputable, and necessary third-party libraries and frameworks.  
* Keep all dependencies up-to-date to patch known vulnerabilities (CVEs). Integrate automated **vulnerability scanning** and Software Composition Analysis (SCA) into the build process.  
* **Verify downloaded dependencies** using checksums or signatures where possible to guard against supply chain attacks.

### **Error Handling and Visibility**

* Implement consistent and robust exception handling that **fails securely**.  
* Generic error messages should be displayed to the end-user (e.g., "An unexpected error occurred"). Detailed error information (stack traces, system paths) must **only** be logged securely for internal teams and **never** exposed publicly.

## **Project Structure and Artifacts**

### **AI-Generated Documentation and Summary Files**

* **Do not create multiple files summarizing what has been done.** Version control commit messages and inline code comments (when used correctly) are the primary sources of change history and explanation.  
* Use // TODO: for tasks that are not yet complete but are planned.  
* Use // FIXME: for known issues that need to be addressed.  
* Link temporary comments to issue trackers when possible.

## **Design Principles**

### **Architecture Patterns**

* **Polymorphism**: Prefer polymorphic solutions over conditional logic for varying behaviors.  
* **Dependency Injection**: Favor DI for providing dependencies to improve testability and reduce coupling.  
* **Inversion of Control**: Apply IoC principles where appropriate.

### **Configuration & Flexibility**

* Place configurable parameters at the highest appropriate level of abstraction.  
* Avoid hardcoding values deep within functions or classes.  
* Provide configuration options only for aspects that genuinely need flexibility.

### **Law of Demeter**

* Avoid chains of calls like object.getA().getB().doSomething(). A method should only call methods of the object itself, objects passed as parameters, objects it creates/instantiates, or its direct component objects.

## **Code Readability and Understandability**

### **Naming Conventions**

* Names must **clearly reveal intent and purpose**.  
* If names differ, the difference should reflect a meaningful semantic difference.  
* Use pronounceable names that can be easily spoken in discussions.  
* Replace magic numbers/strings with named constants.  
* Class names should be **nouns** or noun phrases; method names should be **verbs** or verb phrases.

### **Code Organization**

* Use intermediate variables to **explain complex expressions or sub-steps**.  
* Prefer positive conditional statements over negative ones.  
* Encapsulate boundary conditions and edge cases in specific, well-contained locations.

## **Function and Method Rules**

### **Size & Purpose**

* Functions should be **small**—ideally under 20 lines, rarely exceeding 50\.  
* Each function should have **one clear, well-defined responsibility (SRP)**.  
* It should be possible to describe what the function does in a single sentence without using "and" or "or".

### **Arguments and Side Effects**

* Aim for **zero to two arguments**.  
* **Avoid flag arguments**—create separate functions instead.  
* Separate **commands** (functions that cause side effects) from **queries** (functions that return data).  
* If a function must have a side effect, its name should **clearly indicate this**.

## **Comments and Vertical Structure**

### **When to Comment**

* Strive to make code so clear and expressive that it largely **documents itself**.  
* Use comments to explain **why** something is done a certain way, not what it does.  
* Add warnings about **potential pitfalls** or consequences of using/modifying code.

### **Vertical Organization**

* Separate different conceptual blocks of code with blank lines.  
* Declare variables as close as possible to where they are first used.  
* Functions that call each other should follow a **top-down flow** (callee below caller).

## **Refactoring and Testing**

### **Refactoring Guidelines**

* **Test-Driven Refactoring**: Have a comprehensive suite of automated tests *before* starting.  
* **Primary Goal**: Improve internal code structure and readability **without changing external behavior**.  
* **Incremental Changes**: Refactor in small, verifiable steps.  
* **"Boy Scout Rule"**: Leave the code cleaner than you found it.

### **Test Quality (FIRST Principles)**

* Each test method should ideally test a **single logical concept**.  
* **Fast**: Tests should run quickly.  
* **Independent/Isolated**: Tests should not depend on each other or execution order.  
* **Self-Validating**: Tests should clearly indicate pass or fail without manual inspection.  
* Use **descriptive test method names** that explain the scenario and expected outcome.

## **Object and Data Structure Principles**

* Objects should **hide their internal data structures** and expose behavior through methods.  
* Avoid creating hybrid classes that mix the role of **Data Structures** (exposing data) and **Objects** (hiding data and exposing behavior).  
* Base classes should **not have knowledge of their subclasses**.  
* Favor instance methods over static methods—use static methods primarily for utility functions or factory methods.
