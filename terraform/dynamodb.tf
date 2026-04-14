# DynamoDB Table for todos
resource "aws_dynamodb_table" "todos" {
  name           = "todos"
  billing_mode   = "PAY_PER_REQUEST"
  hash_key       = "id"

  attribute {
    name = "id"
    type = "S"
  }

  tags = {
    Name = "TodosTable"
  }
}

# Output
output "dynamodb_table_name" {
  value = aws_dynamodb_table.todos.name
}
