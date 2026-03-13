# Super-Clean-Code-Guidelines
Super Clean Code Guidelines, optimized for AI IDEs like Cursor and Windsurf. It prioritizes human readability, simplicity, and proactive Security-by-Design. By enforcing modularity, small functions, and strict input validation, it ensures AI-generated code remains secure and maintainable.

## **How to Use**

### **For AI IDEs (Cursor/Windsurf)**

1. **Apply Rules:** Copy the `.cursorrules` file from this repo into your project's root directory.
2. **Context:** The AI will now automatically follow the "Super Clean" logic—limiting function size, enforcing security, and ensuring modularity.

### **For Developers**

* **Readability:** Optimize every line for the reader.
* **Security:** Treat all external inputs as hostile and never hardcode secrets.
* **Boy Scout Rule:** Improve the structure of any file you modify.

## **Key Guidelines Summary**

* **Functions:** Small, single-purpose, and limited to two arguments.
* **Security:** Use parameterized queries and mandatory TLS/SSL.
* **Organization:** Keep logic top-down and hide internal data structures.
* **Documentation:** Code should be self-documenting; comments explain "why," not "how".
