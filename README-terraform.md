# Payment App Terraform Infrastructure

Reusable Terraform modules for deploying a payment application on AWS.

## Architecture

- **VPC**: Custom VPC with public/private subnets
- **ECS**: Fargate cluster with Application Load Balancer
- **RDS**: PostgreSQL database in private subnets

## Usage

1. **Initialize Terraform:**
   ```bash
   terraform init
   ```

2. **Create terraform.tfvars:**
   ```bash
   cp terraform.tfvars.example terraform.tfvars
   # Edit terraform.tfvars with your values
   ```

3. **Plan and Apply:**
   ```bash
   terraform plan
   terraform apply
   ```

## Customization

Modify `terraform.tfvars` to customize:
- AWS region and availability zones
- VPC and subnet CIDR blocks
- Container image and scaling settings
- Database configuration

## Modules

- `modules/vpc`: VPC, subnets, internet gateway
- `modules/ecs`: ECS cluster, ALB, security groups
- `modules/rds`: PostgreSQL database with security

## Outputs

- `load_balancer_dns`: Application URL
- `database_endpoint`: Database connection endpoint
