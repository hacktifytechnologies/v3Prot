# 🧠 Assessment — IAF-MBS Pickle Challenge

---

## ❓ MCQs

### 1. What vulnerability is exploited?

A. XSS  
B. SQL Injection  
C. Insecure Deserialization  
D. SSRF  

**Answer: C**

---

### 2. Which method enables execution in pickle?

A. __init__  
B. __reduce__  
C. __str__  
D. __repr__  

**Answer: B**

---

### 3. Why is allowing builtins dangerous?

A. Performance issue  
B. Memory leak  
C. Enables function execution  
D. Blocks imports  

**Answer: C**

---

### 4. What triggers flag retrieval?

A. Valid JSON  
B. Payload length  
C. ACCESS_GRANTED output  
D. HTTP 200  

**Answer: C**

---

### 5. What is the correct MD5 hash of the flag ?

A. `682c37357c28c3c473801d461c2391fb`  
B. `b0d08903e740e345461eb80195f7840d`  
C. `8fae299be557c7a0fdcd923e05f4a68f` 
D. `b5600e06fd0b9bd95482ed46f9ed3e20`

**Answer: B**

---

## 📝 Short Answers

### Q1. Main vulnerability?
Unsafe pickle deserialization.

---

### Q2. How was sandbox bypassed?
Using `__reduce__` to call builtins.print.

---

### Q3. Fix?
Avoid pickle, use JSON or strict validation.