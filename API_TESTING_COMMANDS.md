# Task Manager API — Testing Commands (with JWT Authentication)

> Make sure your server is running before testing:
> ```powershell
> uvicorn main:app --reload
> ```
> API Base URL: `http://127.0.0.1:8000`
> Interactive Docs: `http://127.0.0.1:8000/docs`

> **IMPORTANT:** Because the API now uses JWT Authentication, you must first register a user and log in to receive an `access_token`. You will then use this token in the `Authorization` header for all task-related endpoints.
> Replace `<YOUR_TOKEN>` in the commands below with your actual access token.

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

## 2. Register a New User (POST)

**curl.exe**
```powershell
curl.exe --% -X POST http://127.0.0.1:8000/register -H "Content-Type: application/json" -d "{\"username\": \"testuser\", \"password\": \"testpass\"}"
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/register" -Method POST -ContentType "application/json" -Body '{"username": "testuser", "password": "testpass"}'
```

---

## 3. Log In to Get Access Token (POST)

**curl.exe**
```powershell
curl.exe --% -X POST http://127.0.0.1:8000/token -H "Content-Type: application/x-www-form-urlencoded" -d "username=testuser&password=testpass"
```
*(Copy the `access_token` from the response)*

**Invoke-RestMethod**
```powershell
$response = Invoke-RestMethod -Uri "http://127.0.0.1:8000/token" -Method POST -ContentType "application/x-www-form-urlencoded" -Body @{username="testuser"; password="testpass"}
$token = $response.access_token
$headers = @{ Authorization = "Bearer $token" }
echo $token
```
*(You can use the `$headers` variable in subsequent PowerShell commands)*

---

## 4. Add Tasks (POST)

**curl.exe**
```powershell
curl.exe --% -X POST http://127.0.0.1:8000/tasks -H "Authorization: Bearer <YOUR_TOKEN>" -H "Content-Type: application/json" -d "{\"description\": \"Buy groceries\", \"is_complete\": false}"

curl.exe --% -X POST http://127.0.0.1:8000/tasks -H "Authorization: Bearer <YOUR_TOKEN>" -H "Content-Type: application/json" -d "{\"description\": \"Finish homework\", \"is_complete\": false}"
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method POST -Headers $headers -ContentType "application/json" -Body '{"description": "Buy groceries", "is_complete": false}'

Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method POST -Headers $headers -ContentType "application/json" -Body '{"description": "Finish homework", "is_complete": false}'
```

---

## 5. Show All Tasks (GET)

**curl.exe**
```powershell
curl.exe -H "Authorization: Bearer <YOUR_TOKEN>" http://127.0.0.1:8000/tasks
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method GET -Headers $headers
```

---

## 6. Show Task by ID (GET)

*(Assuming your first task got ID 1, not 0, because auto-increment in MySQL starts at 1 by default)*

**curl.exe**
```powershell
curl.exe -H "Authorization: Bearer <YOUR_TOKEN>" http://127.0.0.1:8000/tasks/1
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks/1" -Method GET -Headers $headers
```

---

## 7. Update Task Status (PUT)

**curl.exe**
```powershell
curl.exe --% -X PUT http://127.0.0.1:8000/tasks/1 -H "Authorization: Bearer <YOUR_TOKEN>" -H "Content-Type: application/json" -d "{\"is_complete\": true}"
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks/1" -Method PUT -Headers $headers -ContentType "application/json" -Body '{"is_complete": true}'
```

---

## 8. Show Certain Tasks — Pagination (GET with Query Params)

**curl.exe**
```powershell
curl.exe -H "Authorization: Bearer <YOUR_TOKEN>" "http://127.0.0.1:8000/tasks?skip=0&limit=2"
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks?skip=0&limit=2" -Method GET -Headers $headers
```

---

## 9. Delete a Task (DELETE)

**curl.exe**
```powershell
curl.exe -X DELETE -H "Authorization: Bearer <YOUR_TOKEN>" http://127.0.0.1:8000/tasks/1
```

**Invoke-RestMethod**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks/1" -Method DELETE -Headers $headers
```

---

## 10. Test 404 Error or 401 Unauthorized

**curl.exe** (No token - should be 401 Unauthorized)
```powershell
curl.exe http://127.0.0.1:8000/tasks
```

**Invoke-RestMethod** (No token)
```powershell
try {
    Invoke-RestMethod -Uri "http://127.0.0.1:8000/tasks" -Method GET
} catch {
    $_.Exception.Response.StatusCode
}
```

---

> **PowerShell Tip:** For `curl.exe` commands with JSON bodies, always use `--% ` (stop-parsing token) so PowerShell passes the escaped quotes literally to curl. For URLs with `&`, wrap the URL in double quotes.
