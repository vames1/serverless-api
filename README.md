# 🚀 Serverless Todo API

A fully serverless REST API built with AWS Lambda, API Gateway and DynamoDB. No servers to manage — pay only when the API is called!

---

## 🏗️ Architecture
---

## 🚀 Technologies Used

| Technology | Purpose |
|------------|---------|
| **AWS Lambda** | Serverless function handling all API logic |
| **AWS API Gateway** | HTTP endpoint routing requests to Lambda |
| **AWS DynamoDB** | NoSQL database storing todo items |
| **Terraform** | Infrastructure as Code |
| **Python** | Lambda function language |

---

## 📁 Project Structure
---

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /todos | Create a new todo |
| GET | /todos | List all todos |
| GET | /todos/{id} | Get a single todo |
| PUT | /todos/{id} | Update a todo |
| DELETE | /todos/{id} | Delete a todo |

---

## 🚀 How to Deploy

**1. Clone the repository:**
```bash
git clone https://github.com/vames1/serverless-api.git
cd serverless-api
```

**2. Zip the Lambda function:**
```bash
cd lambda
zip function.zip index.py
```

**3. Deploy with Terraform:**
```bash
cd ../terraform
terraform init
terraform apply -auto-approve
```

**4. Test the API:**
```bash
# Create a todo
curl -X POST https://YOUR_API_URL/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn AWS Lambda"}'

# List all todos
curl https://YOUR_API_URL/todos
```

---

## 🌍 Key Features

- ✅ Fully serverless — no servers to manage
- ✅ Auto scaling — handles any traffic
- ✅ Pay per use — no idle costs
- ✅ Full CRUD operations
- ✅ DynamoDB for fast NoSQL storage
- ✅ CORS enabled for browser access

---

## 👨‍💻 Author

**Victor Oluwaseyi Akindiose**
Cloud Engineer | Lagos, Nigeria
- 🌍 Portfolio: https://vames1.github.io
- 🐙 GitHub: https://github.com/vames1
