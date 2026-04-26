# Task Manager API — Testing Commands

> Make sure your server is running before testing:
> ```powershell
> uvicorn main:app --reload
> ```
> API Base URL: `http://127.0.0.1:8000`
> Interactive Docs: `http://127.0.0.1:8000/docs`

---

## 1. Check API is Running

**curl.exe**
```powershell
curl.exe http://127.0.0.1:8000/
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/" -Method GET
```

---

## 2. Add Tasks (POST)

**curl.exe**
```powershell
curl.exe --% -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d "{\"description\": \"Buy groceries\", \"is_complete\": false}"

curl.exe --% -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d "{\"description\": \"Finish homework\", \"is_complete\": false}"

curl.exe --% -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d "{\"description\": \"Clean the house\", \"is_complete\": true}"

curl.exe --% -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d "{\"description\": \"Read a book\", \"is_complete\": false}"
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method POST -ContentType "application/json" -Body '{"description": "Buy groceries", "is_complete": false}'

Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method POST -ContentType "application/json" -Body '{"description": "Finish homework", "is_complete": false}'

Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method POST -ContentType "application/json" -Body '{"description": "Clean the house", "is_complete": true}'

Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method POST -ContentType "application/json" -Body '{"description": "Read a book", "is_complete": false}'
```

---

## 3. Show All Tasks (GET)

**curl.exe**
```powershell
curl.exe http://127.0.0.1:8000/tasks
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method GET
```

---

## 4. Show Task by ID (GET)

**curl.exe**
```powershell
curl.exe http://127.0.0.1:8000/tasks/0
curl.exe http://127.0.0.1:8000/tasks/2
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks/0" -Method GET
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks/2" -Method GET
```

---

## 5. Update Task Status (PUT)

**curl.exe**
```powershell
curl.exe --% -X PUT http://127.0.0.1:8000/tasks/0 -H "Content-Type: application/json" -d "{\"is_complete\": true}"
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks/0" -Method PUT -ContentType "application/json" -Body '{"is_complete": true}'
```

---

## 6. Show Certain Tasks — Pagination (GET with Query Params)

**curl.exe**
```powershell
# First 2 tasks (skip=0, limit=2)
curl.exe "http://127.0.0.1:8000/tasks?skip=0&limit=2"

# Skip first task, get next 2
curl.exe "http://127.0.0.1:8000/tasks?skip=1&limit=2"
```

**Invoke-RestMethod**
```powershell
# First 2 tasks (skip=0, limit=2)
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks?skip=0&limit=2" -Method GET

# Skip first task, get next 2
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks?skip=1&limit=2" -Method GET
```

---

## 7. Delete a Task (DELETE)

**curl.exe**
```powershell
curl.exe -X DELETE http://127.0.0.1:8000/tasks/1
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks/1" -Method DELETE
```

---

## 8. Verify Deletion — Show All Tasks Again

**curl.exe**
```powershell
curl.exe http://127.0.0.1:8000/tasks
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method GET
```

---

## 9. Test 404 Error — Non-Existent Task

**curl.exe**
```powershell
curl.exe http://127.0.0.1:8000/tasks/999
```

**Invoke-RestMethod**
```powershell
try {
    Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks/999" -Method GET
} catch {
    $_.Exception.Response.StatusCode
}
```

---

> **PowerShell Tip:** For `curl.exe` commands with JSON bodies, always use `--% ` (stop-parsing token) so PowerShell passes the escaped quotes literally to curl. For URLs with `&`, wrap the URL in double quotes.
