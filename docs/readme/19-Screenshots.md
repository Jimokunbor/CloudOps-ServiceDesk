# Screenshots

## 1. Introduction

I maintain this document as a visual record of my CloudOps ServiceDesk implementation, from the initial FastAPI application through AWS infrastructure, security validation and container delivery. Each figure retains its original evidence number. Historical deployment evidence records the state at the time of testing, not necessarily resources running today.

Authentication and ticket management have separate implementation documentation. Dedicated screenshots for individual registration, login, ticket creation, listing, assignment and dashboard operations are not identified in this inventory. Authentication integration and database migration evidence are recorded in Figures 161 and 155 respectively.

## 2. Backend Foundation

### Figure 001. FastAPI Startup

I verified the successful startup of the FastAPI application using the Uvicorn ASGI server. The application completed initialization successfully and is ready to receive HTTP requests.

![FastAPI Startup](../../screenshots/01-backend/01-fastapi-terminal.png)

### Figure 002. Home Endpoint

I recorded that the CloudOps ServiceDesk API is running correctly by successfully responding through the root endpoint. The response confirms the application status, execution environment, and current API version.

![Home Endpoint](../../screenshots/01-backend/02-home-endpoint.png)

### Figure 003. Swagger API Documentation

Displays the automatically generated OpenAPI (Swagger UI) documentation, including Authentication endpoints, Ticket Management endpoints, request schemas, response models and interactive API testing capabilities.

![Swagger API Documentation](../../screenshots/01-backend/03-swagger-ui.png)

## 3. Containerization, Database and Application Services

### Figure 004. Docker Compose

I verified the successful deployment of the complete CloudOps ServiceDesk multi-container platform using Docker Compose. The deployment includes FastAPI, PostgreSQL, Redis and Nginx operating together as an integrated application stack.

![Docker Compose](../../screenshots/01-backend/04-docker-compose-running.png)

### Figure 005. Docker Desktop

Displays Docker Desktop managing the CloudOps ServiceDesk application, confirming that all application containers are running successfully.

![Docker Desktop](../../screenshots/01-backend/05-docker-desktop-running.png)

### Figure 006. PostgreSQL Database

I verified the successful deployment of the PostgreSQL database inside a Docker container. The screenshot shows the `cloudops_db` database connected through pgAdmin with the project schema available for application use.

![PostgreSQL Database](../../screenshots/01-backend/06-postgresql-database.png)

### Figure 007. Swagger Through Nginx

I recorded that Nginx successfully exposes the FastAPI Swagger documentation through the standard HTTP port, confirming correct reverse proxy configuration.

![Swagger Through Nginx](../../screenshots/01-backend/07-swagger-docker.png)

### Figure 008. Nginx Reverse Proxy

I verified the successful routing of client requests through the Nginx reverse proxy to the FastAPI application, confirming a production-style networking architecture.

![Nginx Reverse Proxy](../../screenshots/01-backend/08-nginx-running.png)

### Figure 009. Health API Documentation

I recorded the Health API endpoint exposed through the automatically generated OpenAPI (Swagger) documentation. The endpoint provides a standardized mechanism for verifying the operational status of the CloudOps ServiceDesk platform.

![Health API Documentation](../../screenshots/01-backend/09-health-swagger.png)

### Figure 010. FastAPI Health Endpoint

I verified the successful application health verification through the FastAPI service. The endpoint returns the application's operational status, application name, version, deployment environment and current timestamp.

![FastAPI Health Endpoint](../../screenshots/01-backend/10-health-endpoint.png)

### Figure 011. Docker Health Check

I recorded Docker's built-in health monitoring successfully verifying the operational status of the FastAPI application. The application container reports a healthy status after executing automated health checks against the `/health` endpoint.

![Docker Health Check](../../screenshots/01-backend/11-docker-healthcheck.png)

### Figure 012. Structured Logging

I verified the successful structured application logging. The evidence shows that the application generates and writes structured log entries to the `cloudops.log` file, recording application startup, environment information and infrastructure connectivity.

![Structured Logging](../../screenshots/01-backend/12-log-file-verification.png)

### Figure 013. Environment Configuration

I verified the successful separation of application environments through dedicated Development and Production configuration modules. This implementation provides a scalable configuration strategy suitable for enterprise deployment.

![Environment Configuration](../../screenshots/01-backend/13-development-environment.png)

### Figure 014. Redis Integration

I verified the successful integration of Redis as the platform's in-memory cache and message broker. The application establishes a connection with Redis during startup and confirms service availability.

![Redis Integration](../../screenshots/01-backend/14-redis-integration.png)

### Figure 015. Celery Background Processing

I verified the successful asynchronous background task execution using Celery and Redis. The evidence shows that notification tasks are dispatched by the FastAPI application, received by the Celery worker, processed successfully and completed without blocking client requests.

![Celery Background Processing](../../screenshots/01-backend/15-celery-background-task-execution.png)

### Figure 016. Docker Multi-Container Platform

I recorded the complete CloudOps ServiceDesk platform operating as a production-style multi-container environment. The evidence shows that FastAPI, PostgreSQL, Redis, Celery and Nginx are all running successfully under Docker Compose.

![Docker Multi-Container Platform](../../screenshots/01-backend/16-docker-multi-container-platform.png)

## 4. AI Service Integration

### Figure 017. AI Module Import Verification

I verified the successful integration of the Artificial Intelligence module into the CloudOps ServiceDesk application. The evidence shows that the AI service imports successfully without errors, verifying that the enterprise AI architecture has been correctly configured and is available for use by the application.

![AI Module Import Verification](../../screenshots/01-backend/17-ai-module-import-verification.png)

### Figure 018. AI API Documentation

I verified the successful registration of the Artificial Intelligence service within the automatically generated OpenAPI (Swagger UI) documentation. The evidence shows that the AI module exposes dedicated endpoints for ticket classification, ticket summarization and priority recommendation as part of the enterprise REST API.

![AI API Documentation](../../screenshots/01-backend/18-ai-swagger-ui.png)

### Figure 019. AI Runtime Verification

I verified the successful runtime integration of the Artificial Intelligence service with the CloudOps ServiceDesk platform. The evidence shows that the FastAPI application, Celery worker and AI service initialize correctly during application startup, verifying that the AI service layer is fully operational within the enterprise application.

![AI Runtime Verification](../../screenshots/01-backend/19-ai-runtime-verification.png)

### Figure 020. AI Service Testing

I verified the successful testing of the CloudOps ServiceDesk Artificial Intelligence service through the Swagger UI. The evidence shows that the AI module is fully integrated into the application and exposes ticket classification, ticket summarization and priority recommendation endpoints. It also verifies successful execution of all three AI requests and their JSON responses, demonstrating that the internal AI service layer is operational and prepared for future integration with external Large Language Model (LLM) providers.

![AI Service Testing](../../screenshots/01-backend/20-ai-service-testing.png)

## 5. Terraform and AWS Infrastructure

### Figure 021. Terraform Project Structure

I recorded the professional Terraform project structure adopted for the CloudOps ServiceDesk infrastructure. The evidence shows the organization of Terraform configuration files, reusable modules, environment directories and supporting scripts, following Infrastructure as Code (IaC) best practices for enterprise cloud deployments.

![Terraform Project Structure](../../screenshots/01-backend/21-terraform-project-structure.png)

### Figure 022. Terraform Installation Verification

I verified the successful installation and verification of Terraform on the local development environment. The evidence shows that Terraform is correctly installed and accessible from the command line, providing the foundation for infrastructure provisioning and management.

![Terraform Installation Verification](../../screenshots/01-backend/22-terraform-installation-verification.png)

### Figure 023. AWS CLI Installation Verification

I verified the successful installation and configuration of the AWS Command Line Interface (AWS CLI). The evidence shows that the AWS CLI is installed correctly and available for authenticating and interacting with AWS services from the local development environment.

![AWS CLI Installation Verification](../../screenshots/01-backend/23-aws-cli-installation-verification.png)

### Figure 024. Terraform Initialization

I verified the successful initialization of the Terraform working directory. The evidence shows that Terraform downloaded the required provider plugins, initialized the backend configuration and prepared the project for infrastructure provisioning.

![Terraform Initialization](../../screenshots/01-backend/24-terraform-initialization.png)

### Figure 025. Terraform Validation

I verified the successful validation of the Terraform configuration. The evidence shows that all Terraform configuration files are syntactically correct and free from validation errors, ensuring that the infrastructure definition is ready for planning and deployment.

![Terraform Validation](../../screenshots/01-backend/25-terraform-validation.png)

### Figure 026. Terraform Formatting

I verified the successful formatting of the Terraform configuration using HashiCorp's official formatting standard. The evidence shows that the infrastructure code follows a consistent and professional coding style across all Terraform configuration files.

![Terraform Formatting](../../screenshots/01-backend/26-terraform-formatting.png)

### Figure 027. Terraform Execution Plan

I verified the successful execution of the Terraform planning phase. The evidence shows that Terraform compared the current configuration with the AWS environment and generated an execution plan, verifying that the infrastructure state matches the configuration before deployment.

![Terraform Execution Plan](../../screenshots/01-backend/27-terraform-plan.png)

### Figure 028. Terraform Provider Verification

I verified the successful configuration and verification of the Terraform AWS provider. The evidence shows that Terraform is correctly configured to authenticate and communicate with Amazon Web Services, establishing the foundation for Infrastructure as Code (IaC) deployments.

![Terraform Provider Verification](../../screenshots/01-backend/28-terraform-provider-verification.png)

### Figure 029. Terraform Variables Verification

I verified the successful implementation of reusable Terraform input variables. The evidence shows that project configuration values have been centralized, improving infrastructure flexibility, consistency and maintainability across the CloudOps ServiceDesk project.

![Terraform Variables Verification](../../screenshots/01-backend/29-terraform-variables-verification.png)

### Figure 030. Terraform Local Values

I verified the successful implementation of Terraform local values. The evidence shows that reusable project naming conventions and common configuration values have been centralized, reducing code duplication while improving readability and maintainability.

![Terraform Local Values](../../screenshots/01-backend/30-terraform-local-values.png)

### Figure 031. Virtual Private Cloud (VPC) Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the Virtual Private Cloud (VPC). The evidence shows that Terraform identified the required networking resources and generated an execution plan for review prior to infrastructure deployment.

![Virtual Private Cloud (VPC) Terraform Plan](../../screenshots/01-backend/31-vpc-terraform-plan.png)

### Figure 032. Virtual Private Cloud (VPC) Deployment

I verified the successful deployment of the Virtual Private Cloud (VPC) using Terraform. The evidence shows that the networking infrastructure was provisioned successfully within the AWS environment.

![Virtual Private Cloud (VPC) Deployment](../../screenshots/01-backend/32-vpc-deployment-success.png)

### Figure 033. AWS VPC Verification

I verified the successful verification of the deployed Virtual Private Cloud within the AWS Management Console. The evidence shows that the VPC was created successfully with the expected configuration and is ready to host cloud infrastructure resources.

![AWS VPC Verification](../../screenshots/01-backend/33-vpc-aws-console-verification.png)

### Figure 034. VPC Resource Tags

I verified the successful implementation of standardized resource tagging for the Virtual Private Cloud. The evidence shows that consistent naming and tagging conventions have been applied to support infrastructure organization, governance and lifecycle management.

![VPC Resource Tags](../../screenshots/01-backend/34-vpc-resource-tags.png)

### Figure 035. Public Subnets Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the public subnets. The evidence shows that Terraform identified the required subnet resources and generated the expected infrastructure execution plan.

![Public Subnets Terraform Plan](../../screenshots/01-backend/35-public-subnets-plan.png)

### Figure 036. Public Subnets Deployment

I verified the successful deployment of the public subnets using Terraform. The evidence shows that the public networking infrastructure was provisioned successfully across multiple Availability Zones.

![Public Subnets Deployment](../../screenshots/01-backend/36-public-subnets-apply.png)

### Figure 037. Public Subnet 1 Verification

I verified the successful verification of the first public subnet within the AWS Management Console. The evidence shows that the subnet has been created successfully with the expected network configuration.

![Public Subnet 1 Verification](../../screenshots/01-backend/37-public-subnet-1-aws-verification.png)

### Figure 038. Public Subnet 2 Verification

I verified the successful verification of the second public subnet within the AWS Management Console. The evidence shows that the subnet was provisioned successfully to provide high availability within the cloud infrastructure. The inventory filename refers to subnet 1; the original description identifies subnet 2. The image requires visual confirmation.

![Public Subnet 2 Verification](../../screenshots/01-backend/38-public-subnet-1-aws-verification.png)

### Figure 039. Private Subnets Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the private subnets. The evidence shows that Terraform generated the expected execution plan for the private networking infrastructure.

![Private Subnets Terraform Plan](../../screenshots/01-backend/39-private-subnets-plan.png)

### Figure 040. Private Subnets Deployment

I verified the successful deployment of the private subnets using Terraform. The evidence shows that isolated networking resources were provisioned successfully for secure backend services.

![Private Subnets Deployment](../../screenshots/01-backend/40-private-subnets-created.png)

### Figure 041. Private Subnet 1 Verification

I verified the successful verification of the first private subnet within the AWS Management Console. The evidence shows that the subnet was created successfully for hosting private infrastructure resources.

![Private Subnet 1 Verification](../../screenshots/01-backend/41-private-subnet-1.png)

### Figure 042. Private Subnet 2 Verification

I verified the successful verification of the second private subnet within the AWS Management Console. The evidence shows that the subnet was provisioned successfully to support highly available private workloads.

![Private Subnet 2 Verification](../../screenshots/01-backend/42-private-subnet-2.png)

### Figure 043. Internet Gateway Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the Internet Gateway. The evidence shows that Terraform identified the required internet connectivity resource prior to deployment.

![Internet Gateway Terraform Plan](../../screenshots/01-backend/43-internet-gateway-plan.png)

### Figure 044. Internet Gateway Deployment

I verified the successful deployment of the Internet Gateway using Terraform. The evidence shows that outbound internet connectivity was successfully established for public cloud resources.

![Internet Gateway Deployment](../../screenshots/01-backend/44-internet-gateway-created.png)

### Figure 045. Internet Gateway Verification

I verified the successful verification of the deployed Internet Gateway within the AWS Management Console. The evidence shows that the gateway has been correctly attached to the CloudOps ServiceDesk Virtual Private Cloud.

![Internet Gateway Verification](../../screenshots/01-backend/45-internet-gateway-verification.png)

### Figure 046. Public Route Table Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the public route table. The evidence shows that Terraform generated the expected routing configuration for internet-facing resources.

![Public Route Table Terraform Plan](../../screenshots/01-backend/46-public-route-table-terraform-plan.png)

### Figure 047. Public Route Table Deployment

I verified the successful deployment of the public route table using Terraform. The evidence shows that internet routing was configured successfully for the public subnets.

![Public Route Table Deployment](../../screenshots/01-backend/47-public-route-table-terraform-created.png)

### Figure 048. Public Route Table Verification

I verified the successful verification of the public route table within the AWS Management Console. The evidence shows that public routing has been configured correctly to support internet connectivity.

![Public Route Table Verification](../../screenshots/01-backend/48-public-route-table-verification.png)

### Figure 049. Private Route Table Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the private route table. The evidence shows that Terraform generated the required routing configuration for private network resources.

![Private Route Table Terraform Plan](../../screenshots/01-backend/49-Terraform%20Private%20Route%20Table%20Plan.png)

### Figure 050. Private Route Table Deployment

I verified the successful deployment of the private route table using Terraform. The evidence shows that secure routing for private infrastructure resources was provisioned successfully.

![Private Route Table Deployment](../../screenshots/01-backend/50-Terraform%20Private%20Route%20Table%20apply.png)

### Figure 051. Private Route Table Verification

I verified the successful verification of the private route table within the AWS Management Console. The evidence shows that private routing has been configured correctly for isolated cloud resources.

![Private Route Table Verification](../../screenshots/01-backend/51-AWS%20Private%20Route%20Table%20Verification.png)

### Figure 052. NAT Gateway Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the NAT Gateway. The evidence shows that Terraform identified the required outbound networking resources prior to deployment.

![NAT Gateway Terraform Plan](../../screenshots/01-backend/52-nat-gateway-terraform-plan.png)

### Figure 053. NAT Gateway Deployment

I verified the successful deployment of the NAT Gateway using Terraform. The evidence shows that secure outbound internet connectivity was successfully provisioned for resources located within the private subnets.

![NAT Gateway Deployment](../../screenshots/01-backend/53-nat-gateway-terraform-apply.png)

### Figure 054. NAT Gateway Verification

I verified the successful verification of the deployed NAT Gateway within the AWS Management Console. The evidence shows that the gateway is operational and ready to provide outbound internet access for private cloud resources.

![NAT Gateway Verification](../../screenshots/01-backend/54-nat-gateway-verification.png)

### Figure 055. Security Groups Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the Security Groups. The evidence shows that Terraform identified the required firewall rules protecting the cloud infrastructure.

![Security Groups Terraform Plan](../../screenshots/01-backend/55-Terraform%20Security%20Groups%20Plan.png)

### Figure 056. Security Groups Deployment

I verified the successful deployment of the Security Groups using Terraform. The evidence shows that network access control rules were successfully provisioned for the CloudOps ServiceDesk infrastructure.

![Security Groups Deployment](../../screenshots/01-backend/56-Terraform%20Security%20Groups%20Deployment.png)

### Figure 057. Web Security Group Verification

I verified the successful verification of the Web Server Security Group within the AWS Management Console. The evidence shows that the required inbound HTTP and SSH rules were configured correctly to allow secure administrative access and public web traffic.

![Web Security Group Verification](../../screenshots/01-backend/57-AWS%20Web%20Security%20Group%20Verification.png)

### Figure 058. PostgreSQL Security Group Verification

I verified the successful verification of the PostgreSQL database Security Group within the AWS Management Console. The evidence shows that database connectivity has been restricted according to the planned infrastructure security design.

![PostgreSQL Security Group Verification](../../screenshots/01-backend/58-AWS%20PostgreSQL%20Security%20Group%20Verification.png)

### Figure 059. Application Load Balancer Security Group Verification

I recorded the Application Load Balancer security group configuration in AWS. The inventory identifies this figure as ALB-specific rather than a verification of all security groups.

![Application Load Balancer Security Group Verification](../../screenshots/01-backend/59-AWS%20ALB%20Security%20Group%20Verification.png)

### Figure 060. EC2 Deployment Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the Amazon EC2 web server. The evidence shows that Terraform generated the expected execution plan for the compute infrastructure.

![EC2 Deployment Terraform Plan](../../screenshots/01-backend/60-Terraform-EC2-Deployment-Plan.png)

### Figure 061. EC2 Deployment

I verified the successful deployment of the Amazon EC2 web server using Terraform. The evidence shows that the compute instance, IAM role and associated cloud resources were provisioned successfully.

![EC2 Deployment](../../screenshots/01-backend/61-Terraform-EC2-Deployment-Completed.png)

### Figure 062. EC2 Web Server Verification

I verified the successful verification of the deployed EC2 web server within the AWS Management Console. The evidence shows that the instance is running successfully with the expected networking configuration, IAM role, security group and public connectivity.

![EC2 Web Server Verification](../../screenshots/01-backend/62-EC2-Web-Server-Verification.png)

### Figure 063. CloudOps ServiceDesk Web Application Deployment

I verified the successful deployment of the CloudOps ServiceDesk web application on the Amazon EC2 web server. The evidence shows that Apache was configured successfully through Terraform User Data and automatically serves the CloudOps ServiceDesk landing page.

![CloudOps ServiceDesk Web Application Deployment](../../screenshots/01-backend/63-CloudOps%20ServiceDesk%20Web%20Application%20Successfully%20Deployed%20over%20public%20IP%20address.png)

### Figure 064. CloudOps ServiceDesk Public DNS Access

I recorded access to the CloudOps ServiceDesk web page using the EC2 public DNS name after configuring the networking and Apache web server.

![CloudOps ServiceDesk Public DNS Access](../../screenshots/01-backend/64-CloudOps%20ServiceDesk%20Web%20Application%20Accessed%20Using%20Public%20DNS.png)

### Figure 065. Application Load Balancer Terraform Deployment

I verified the successful execution of the Terraform deployment for the Application Load Balancer (ALB). The evidence shows that Terraform successfully provisioned the Application Load Balancer, Target Group, Target Group Attachment and HTTP Listener within the CloudOps ServiceDesk AWS infrastructure.

![Application Load Balancer Terraform Deployment](../../screenshots/01-backend/65-Application-Load-Balancer-apply.png)

### Figure 066. Application Load Balancer Deployment Verification

I verified the successful verification of the deployed Application Load Balancer within the AWS Management Console. The evidence shows that the Application Load Balancer is active, internet-facing, associated with the correct Virtual Private Cloud (VPC), deployed across multiple Availability Zones and configured with the expected resource tags.

![Application Load Balancer Deployment Verification](../../screenshots/01-backend/66-Application-Load-Balancer-Deployment-Completed.png)

### Figure 067. Application Load Balancer DNS Verification

I verified the successful verification of the public Domain Name System (DNS) endpoint assigned to the Application Load Balancer. The evidence shows that AWS generated a public DNS name, providing a single entry point through which users can access the CloudOps ServiceDesk web application.

![Application Load Balancer DNS Verification](../../screenshots/01-backend/67-Application-Load-Balancer-DNS-Verification.png)

### Figure 068. Target Group Health Verification

I verified the successful verification of the Application Load Balancer Target Group. The evidence shows that the registered Amazon EC2 web server passed the configured health checks and is reported as healthy, verifying that the Application Load Balancer can successfully route client requests to the backend web server.

![Target Group Health Verification](../../screenshots/01-backend/68-Target-Group-Health-Verification.png)

### Figure 069. Application Load Balancer Listener Verification

I verified the successful verification of the HTTP Listener configured for the Application Load Balancer. The evidence shows that the listener is configured to receive HTTP requests on port 80 and forward incoming traffic to the CloudOps ServiceDesk Target Group, completing the Application Load Balancer request routing configuration.

![Application Load Balancer Listener Verification](../../screenshots/01-backend/69-Application-Load-Balancer-Listener.png)

### Figure 070. Auto Scaling Group Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the Launch Template and Auto Scaling Group. The evidence shows that Terraform generated the required execution plan for the Auto Scaling infrastructure, allowing the planned resources to be reviewed before deployment.

![Auto Scaling Group Terraform Plan](../../screenshots/01-backend/70-auto-scaling-group-terraform-plan.png)

### Figure 071. Auto Scaling Group Deployment

I verified the successful deployment of the Launch Template and Auto Scaling Group using Terraform. The evidence shows that Terraform provisioned both resources successfully and completed the deployment without errors.

![Auto Scaling Group Deployment](../../screenshots/01-backend/71-auto-scaling-group-deployment.png)

### Figure 072. Launch Template Verification

I verified the successful verification of the Launch Template within the AWS Management Console. The evidence shows that the Launch Template has been configured with the Ubuntu Amazon Machine Image (AMI), EC2 instance type, Security Group, IAM Instance Profile and CloudOps ServiceDesk EC2 Key Pair required for launching identical web server instances.

![Launch Template Verification](../../screenshots/01-backend/72-launch-template-verification.png)

### Figure 073. Auto Scaling Group Verification

I verified the successful verification of the deployed Auto Scaling Group within the AWS Management Console. The evidence shows that the Auto Scaling Group is configured with the Launch Template, maintains a desired capacity of two instances, supports automatic scaling between two and four instances and is operating normally.

![Auto Scaling Group Verification](../../screenshots/01-backend/73-auto-scaling-group-verification.png)

### Figure 074. Auto Scaling Instance Verification

I verified the successful verification of the EC2 instances automatically launched by the Auto Scaling Group. The evidence shows that both instances are in the **InService** lifecycle state and have passed the configured health checks, validating successful integration between the Launch Template and Auto Scaling Group.

![Auto Scaling Instance Verification](../../screenshots/01-backend/74-auto-scaling-instance-verification.png)

### Figure 075. Target Group Health Verification

I verified the successful verification of the Application Load Balancer Target Group after integrating the Auto Scaling Group. The evidence shows that all registered EC2 instances are healthy and available to receive application traffic through the Application Load Balancer, validating successful end-to-end load balancing and automatic instance registration.

![Target Group Health Verification](../../screenshots/01-backend/75-target-group-health-verification.png)

## 6. AWS Storage and Database Services

### Figure 076. Amazon S3 Terraform Plan

I verified the successful execution of the Terraform planning phase before deploying the Amazon S3 storage infrastructure. The evidence shows that Terraform identified all S3 resources that would be provisioned, including the storage bucket, versioning, server-side encryption, lifecycle policy, public access protection and ownership controls before deployment.

![Amazon S3 Terraform Plan](../../screenshots/01-backend/76-amazon-s3-terraform-plan.png)

### Figure 077. Amazon S3 Deployment

I verified the successful deployment of the Amazon S3 storage infrastructure using Terraform. The evidence shows that Terraform successfully created the CloudOps ServiceDesk storage bucket together with its security configurations, encryption settings, versioning configuration and lifecycle policy.

![Amazon S3 Deployment](../../screenshots/01-backend/77-amazon-s3-deployment.png)

### Figure 078. Amazon S3 Bucket Verification

I verified the successful verification of the deployed Amazon S3 bucket within the AWS Management Console. The evidence shows that the CloudOps ServiceDesk storage bucket was created successfully and is available for securely storing application files and future project assets.

![Amazon S3 Bucket Verification](../../screenshots/01-backend/78-amazon-s3-bucket-verification.png)

### Figure 079. Amazon S3 Versioning Verification

I verified the successful verification that bucket versioning has been enabled. The evidence shows that Amazon S3 maintains multiple versions of stored objects, providing protection against accidental deletion, unintended modifications and supporting reliable data recovery.

![Amazon S3 Versioning Verification](../../screenshots/01-backend/79-amazon-s3-versioning-verification.png)

### Figure 080. Amazon S3 Server-Side Encryption Verification

I verified the successful verification of server-side encryption for the Amazon S3 bucket. The evidence shows that all newly uploaded objects are automatically encrypted using Amazon S3 managed keys (SSE-S3), ensuring that stored data remains protected while at rest.

![Amazon S3 Server-Side Encryption Verification](../../screenshots/01-backend/80-amazon-s3-encryption-verification.png)

### Figure 081. Amazon RDS PostgreSQL Deployment

I verified the successful deployment of the Amazon RDS PostgreSQL database using Terraform. The evidence shows that Terraform successfully provisioned the managed PostgreSQL database instance and completed the infrastructure deployment without errors.

![Amazon RDS PostgreSQL Deployment](../../screenshots/01-backend/81-amazon-rds-deployment.png)

### Figure 082. Amazon RDS PostgreSQL Verification

I verified the successful verification of the Amazon RDS PostgreSQL database within the AWS Management Console. The evidence shows that the database instance was provisioned successfully and is available for use within the CloudOps ServiceDesk infrastructure.

![Amazon RDS PostgreSQL Verification](../../screenshots/01-backend/82-amazon-rds-verification.png)

### Figure 083. Amazon RDS Connectivity and Security Verification

I verified the successful verification of the networking and security configuration for the Amazon RDS PostgreSQL database. The evidence shows that the database is deployed within the private subnets, associated with the correct Virtual Private Cloud (VPC), protected by a dedicated Security Group and configured as a non-publicly accessible database instance.

![Amazon RDS Connectivity and Security Verification](../../screenshots/01-backend/83-amazon-rds-connectivity.png)

### Figure 084. Amazon RDS Configuration Verification

I verified the successful verification of the Amazon RDS PostgreSQL configuration. The evidence shows the configured database engine, instance class, allocated storage, encryption settings and automated backup configuration for the managed database service.

![Amazon RDS Configuration Verification](../../screenshots/01-backend/84-amazon-rds-configuration.png)

### Figure 085. Amazon RDS Terraform Outputs

I verified the successful generation of Terraform outputs following the Amazon RDS deployment. The evidence shows that Terraform exported the database endpoint, identifier and port, providing the connection details required for future application integration.

![Amazon RDS Terraform Outputs](../../screenshots/01-backend/85-amazon-rds-terraform-outputs.png)

## 7. AWS Secrets and Systems Management

### Figure 086. AWS Secrets Manager Deployment

I verified the successful deployment of AWS Secrets Manager using Terraform. The evidence shows that the database secret and its initial secret version were successfully created and integrated into the CloudOps ServiceDesk infrastructure.

![AWS Secrets Manager Deployment](../../screenshots/01-backend/86-amazon-secrets-manager-deployment.png)

### Figure 087. AWS Secrets Manager Verification

I verified the successful verification of the AWS Secrets Manager secret within the AWS Management Console. The evidence shows the secret name, description, encryption key and resource identifier.

![AWS Secrets Manager Verification](../../screenshots/01-backend/87-amazon-secrets-manager-verification.png)

### Figure 088. Secret Version Verification

I verified the successful creation of the initial secret version. The evidence shows that the current version is securely stored and managed by AWS Secrets Manager.

![Secret Version Verification](../../screenshots/01-backend/88-amazon-secrets-manager-version.png)

### Figure 089. Secret Value Verification

I verified the successful storage of the PostgreSQL database username and password within AWS Secrets Manager. The evidence shows that sensitive credentials are securely managed and protected from direct exposure within the infrastructure code. This figure is retained as a restricted evidence reference until the image has been checked for exposed credentials.

[Secret Value Verification](../../screenshots/01-backend/89-amazon-secrets-manager-secret-value.png)

### Figure 090. Terraform Outputs Verification

I verified the successful completion of the Terraform deployment after integrating AWS Secrets Manager. The evidence shows that the infrastructure remains operational and that Terraform successfully exported the required deployment outputs.

![Terraform Outputs Verification](../../screenshots/01-backend/90-amazon-secrets-manager-terraform-output.png)

### Figure 091. AWS Systems Manager (SSM) Deployment

I verified the successful deployment of AWS Systems Manager (SSM) using Terraform. The evidence shows that the required IAM permissions have been successfully applied to enable secure Systems Manager integration.

![AWS Systems Manager (SSM) Deployment](../../screenshots/01-backend/91-amazon-ssm-deployment.png)

### Figure 092. EC2 IAM Role Verification

I verified the successful verification of the EC2 IAM role configured for AWS Systems Manager. The evidence shows the IAM role, instance profile and associated identity required for secure instance management.

![EC2 IAM Role Verification](../../screenshots/01-backend/92-amazon-ssm-iam-role-verification.png)

### Figure 093. AmazonSSMManagedInstanceCore Policy Verification

I recorded that the AmazonSSMManagedInstanceCore AWS managed policy has been successfully attached to the EC2 IAM role, allowing Systems Manager to securely manage the CloudOps ServiceDesk EC2 instances.

![AmazonSSMManagedInstanceCore Policy Verification](../../screenshots/01-backend/93-amazon-ssm-policy-verification.png)

### Figure 094. AWS Systems Manager Managed Nodes Verification

I verified the successful registration of the CloudOps ServiceDesk EC2 instances with AWS Systems Manager. The evidence shows that the managed nodes are online and available for secure administration.

![AWS Systems Manager Managed Nodes Verification](../../screenshots/01-backend/94-amazon-ssm-managed-nodes.png)

### Figure 095. AWS Systems Manager Session Manager Verification

I verified the successful configuration of AWS Systems Manager Session Manager. The evidence shows that secure remote sessions can be established with the managed EC2 instances without requiring inbound SSH access.

![AWS Systems Manager Session Manager Verification](../../screenshots/01-backend/95-amazon-ssm-session-manager.png)

## 8. AWS Private Networking and DNS

### Figure 096. Amazon VPC Endpoint Deployment

I verified the successful deployment of an Amazon S3 Gateway VPC Endpoint using Terraform, enabling private connectivity between the CloudOps ServiceDesk VPC and Amazon S3 without traversing the public internet.

#### AWS Console Navigation - Figure 096. Amazon VPC Endpoint Deployment

VPC / Endpoints

#### What to expect - Figure 096. Amazon VPC Endpoint Deployment

- The CloudOps ServiceDesk S3 VPC Endpoint is created.
- The endpoint type is Gateway.
- The endpoint status is Available.
- The service name is com.amazonaws.eu-west-1.s3.

![Amazon VPC Endpoint Deployment](../../screenshots/01-backend/96-vpc-endpoint-deployment.png)

### Figure 097. Amazon VPC Endpoint Verification

I recorded verification that the Amazon S3 Gateway VPC Endpoint is correctly configured and associated with the CloudOps ServiceDesk VPC.

#### AWS Console Navigation - Figure 097. Amazon VPC Endpoint Verification

VPC / Endpoints / cloudops-servicedesk-s3-endpoint

#### What to expect - Figure 097. Amazon VPC Endpoint Verification

- The endpoint status is Available.
- The VPC is cloudops-servicedesk-vpc.
- The endpoint service is Amazon S3.
- The associated route table is displayed.

![Amazon VPC Endpoint Verification](../../screenshots/01-backend/97-amazon-vpc-endpoint-verification.png)

### Figure 098. Amazon VPC Peering Deployment

I recorded deployment of a VPC Peering Connection using Terraform to establish secure private communication between two Amazon VPCs.

#### AWS Console Navigation - Figure 098. Amazon VPC Peering Deployment

VPC / Peering Connections

#### What to expect - Figure 098. Amazon VPC Peering Deployment

- The VPC Peering Connection is created.
- The requester and accepter VPCs are displayed.
- The peering status is Active.

![Amazon VPC Peering Deployment](../../screenshots/01-backend/98-amazon-vpc-peering-deployment.png)

### Figure 099. Amazon VPC Peering Verification

I verified the successful verification of the VPC Peering Connection and confirms that both VPCs are securely connected.

#### AWS Console Navigation - Figure 099. Amazon VPC Peering Verification

VPC / Peering Connections / cloudops-servicedesk-vpc-peering

#### What to expect - Figure 099. Amazon VPC Peering Verification

- The peering connection status is Active.
- The requester and accepter VPC information is displayed.
- The requester and accepter CIDR blocks are shown.

![Amazon VPC Peering Verification](../../screenshots/01-backend/99-amazon-vpc-peering-verification.png)

### Figure 100. Amazon VPC Peering Route Verification

I recorded verification that the route tables have been updated to route traffic through the VPC Peering Connection.

#### AWS Console Navigation - Figure 100. Amazon VPC Peering Route Verification

VPC / Route Tables

#### What to expect - Figure 100. Amazon VPC Peering Route Verification

- A route exists for the remote VPC CIDR block.
- The target is the VPC Peering Connection.
- The route status is Active.

![Amazon VPC Peering Route Verification](../../screenshots/01-backend/100-amazon-vpc-peering-routing.png)

### Figure 101. Amazon Route 53 Deployment

I verified the successful deployment of Amazon Route 53 DNS infrastructure using Terraform for the CloudOps ServiceDesk environment.

#### Navigation - Figure 101. Amazon Route 53 Deployment

Terraform CLI

Run:

```bash
terraform apply
```

#### Expected - Figure 101. Amazon Route 53 Deployment

- Route 53 Hosted Zone is created successfully.
- Alias A record is created successfully.
- Terraform reports "Apply complete".
- No deployment errors are displayed.

![Amazon Route 53 Deployment](../../screenshots/01-backend/101-amazon-route53-deployment.png)

### Figure 102. Amazon Route 53 Hosted Zone Verification

I verified the successful creation of the Public Hosted Zone used to manage DNS records for the CloudOps ServiceDesk domain.

#### Navigation - Figure 102. Amazon Route 53 Hosted Zone Verification

AWS Console

- Route 53

- Hosted zones

- cloudopsservicedesk.com

#### Expected - Figure 102. Amazon Route 53 Hosted Zone Verification

- Public Hosted Zone is displayed.
- Domain name is cloudopsservicedesk.com.
- Hosted Zone is active.
- DNS records are available.

![Amazon Route 53 Hosted Zone Verification](../../screenshots/01-backend/102-amazon-route53-hosted-zone-verification.png)

### Figure 103. Amazon Route 53 Alias Record Verification

I verified the successful creation of the Alias A record that routes the CloudOps ServiceDesk domain to the Application Load Balancer.

#### Navigation - Figure 103. Amazon Route 53 Alias Record Verification

AWS Console

- Route 53

- Hosted zones

- cloudopsservicedesk.com

- Select the **A** record

#### Expected - Figure 103. Amazon Route 53 Alias Record Verification

- Record Type is A.
- Alias is enabled.
- Target points to the CloudOps ServiceDesk Application Load Balancer.
- Routing Policy is Simple.

![Amazon Route 53 Alias Record Verification](../../screenshots/01-backend/103-amazon-route53-alias-record-verification.png)

### Figure 104. Amazon Route 53 Name Server Records Verification

I recorded the automatically generated Name Server (NS) records responsible for delegating the CloudOps ServiceDesk domain to Amazon Route 53.

#### Navigation - Figure 104. Amazon Route 53 Name Server Records Verification

AWS Console

- Route 53

- Hosted zones

- cloudopsservicedesk.com

- Select the **NS** record

#### Expected - Figure 104. Amazon Route 53 Name Server Records Verification

- Record Type is NS.
- Four AWS Name Servers are listed.
- Routing Policy is Simple.
- TTL value is displayed.

![Amazon Route 53 Name Server Records Verification](../../screenshots/01-backend/104-amazon-route53-name-server-records.png)

### Figure 105. Amazon Route 53 SOA Record Verification

I recorded the automatically generated Start of Authority (SOA) record that defines the authoritative DNS configuration for the CloudOps ServiceDesk hosted zone.

#### Navigation - Figure 105. Amazon Route 53 SOA Record Verification

1. Open the AWS Management Console.
2. Open Amazon Route 53.
3. Select Hosted zones.
4. Select cloudopsservicedesk.com.
5. Select the SOA record.

#### Expected - Figure 105. Amazon Route 53 SOA Record Verification

- Record Type is SOA.
- Primary Name Server is displayed.
- Administrative Contact is displayed.
- Serial Number is displayed.
- Refresh, Retry, Expire and TTL values are displayed.

![Amazon Route 53 SOA Record Verification](../../screenshots/01-backend/105-amazon-route53-soa-record-verification.png)

### Figure 106. Amazon ACM Terraform Deployment

I recorded the deployment and integration of AWS Certificate Manager (ACM) with the CloudOps ServiceDesk infrastructure using Terraform, including DNS-based certificate validation through Amazon Route 53.

![Amazon ACM Terraform Deployment](../../screenshots/01-backend/106-amazon-acm-terraform-deployment.png)

### Figure 107. Amazon ACM Certificate Validation

I verified the successful SSL/TLS certificate issuance for cloudopsservicedesk.ie through AWS Certificate Manager (ACM), confirming successful DNS validation and integration with the Route 53 hosted zone.

![Amazon ACM Certificate Validation](../../screenshots/01-backend/107-amazon-acm-certificate-validation.png)

### Figure 108. Amazon Route 53 Domain Access Verification

I verified the successful public DNS resolution of cloudopsservicedesk.ie through Amazon Route 53, confirming that the registered domain routes successfully to the Terraform-provisioned CloudOps ServiceDesk application infrastructure.

![Amazon Route 53 Domain Access Verification](../../screenshots/01-backend/108-amazon-route53-domain-access-verification.png)

## 9. FinOps and HTTPS Validation

### Figure 109. AWS Budget Terraform Apply

I verified the successful Terraform deployment of an AWS monthly cost budget for the CloudOps ServiceDesk environment, establishing Infrastructure as Code (IaC) based cloud cost governance and expenditure monitoring.

![AWS Budget Terraform Apply](../../screenshots/01-backend/109-aws-budget-terraform-apply.png)

### Figure 110. AWS Budget Terraform Deployment Verification

I verified the successful verification of the Terraform-provisioned CloudOps ServiceDesk monthly AWS cost budget, confirming the $10 monthly budget limit, healthy status and configured cost alert thresholds.

![AWS Budget Terraform Deployment Verification](../../screenshots/01-backend/110-aws-budget-terraform-deployment-verification.png)

### Figure 111. AWS Budget Notification Email Verification

I verified the successful verification of the AWS Budget notification email recipient, confirming that automated budget and cost threshold notifications can be delivered for CloudOps ServiceDesk expenditure monitoring.

![AWS Budget Notification Email Verification](../../screenshots/01-backend/111-aws-budget-notification-email-verification.png)

### Figure 112. AWS Cost Explorer Service Cost Analysis

I recorded service-level AWS cost analysis using AWS Cost Explorer to identify cost activity across CloudOps ServiceDesk services, including Data Transfer, Secrets Manager, EC2, Elastic Load Balancing, Amazon RDS and Amazon S3.

![AWS Cost Explorer Service Cost Analysis](../../screenshots/01-backend/112-aws-cost-explorer-service-cost-analysis.png)

### Figure 113. AWS RDS Manual Recovery Snapshot Verification

I recorded verification of an encrypted Amazon RDS PostgreSQL manual recovery snapshot before database decommissioning, ensuring that a recoverable backup of the CloudOps ServiceDesk database was preserved.

![AWS RDS Manual Recovery Snapshot Verification](../../screenshots/01-backend/113-aws-rds-manual-recovery-snapshot-verification.png)

### Figure 114. Terraform RDS Decommissioning Verification

I recorded controlled decommissioning of the CloudOps ServiceDesk Amazon RDS PostgreSQL instance through Terraform after recovery protection was established, supporting infrastructure cost optimization while maintaining Infrastructure as Code control.

![Terraform RDS Decommissioning Verification](../../screenshots/01-backend/114-terraform-rds-decommissioning-verification.png)

### Figure 115. AWS RDS Recovery Snapshot Copy Creation

I recorded creation of an encrypted manual Amazon RDS recovery snapshot by copying the latest automated PostgreSQL backup before database decommissioning, preserving a recoverable database asset.

![AWS RDS Recovery Snapshot Copy Creation](../../screenshots/01-backend/115-aws-rds-recovery-snapshot-copy-creation.png)

### Figure 116. AWS RDS Post-Decommission Recovery Snapshot Verification

I recorded post-decommission verification that the encrypted 20 GB PostgreSQL manual recovery snapshot remained available after deletion of the Amazon RDS instance, confirming successful retention of the database recovery asset.

![AWS RDS Post-Decommission Recovery Snapshot Verification](../../screenshots/01-backend/116-aws-rds-post-decommission-recovery-snapshot-verification.png)

### Figure 117. AWS Cost Explorer Post-Optimization Verification

I recorded post-optimization AWS cost monitoring using AWS Cost Explorer, providing service-level verification of near-zero or zero current usage across key CloudOps ServiceDesk AWS services following decommissioning and cost-control activities.

![AWS Cost Explorer Post-Optimization Verification](../../screenshots/01-backend/117-aws-cost-explorer-post-optimization-verification.png)

### Figure 118. Terraform Post-Optimization Infrastructure Verification

I recorded final Terraform infrastructure verification after AWS cost optimization, resource decommissioning, route reconciliation and Terraform state cleanup, confirming that the deployed infrastructure matches the Infrastructure as Code configuration with no pending changes.

![Terraform Post-Optimization Infrastructure Verification](../../screenshots/01-backend/118-terraform-post-optimization-infrastructure-verification.png)

### Figure 119. AWS Budget Forecasted Cost Alert Verification

I recorded operational verification of the CloudOps ServiceDesk AWS monthly cost budget, showing that AWS Budgets automatically triggered an email notification when the forecasted monthly cost exceeded the configured 50% ($5.00) threshold of the $10.00 monthly budget.

![AWS Budget Forecasted Cost Alert Verification](../../screenshots/01-backend/119-aws-budget-forecasted-cost-alert-verification.png)

### Figure 120. Terraform HTTPS Infrastructure Deployment Verification

I verified the successful Terraform deployment of the CloudOps ServiceDesk HTTPS infrastructure, including the Application Load Balancer, target group, HTTP and HTTPS listeners, Route 53 application record and Auto Scaling Group integration.

![Terraform HTTPS Infrastructure Deployment Verification](../../screenshots/01-backend/120-terraform-https-infrastructure-deployment-verification.png)

### Figure 121. AWS Application Load Balancer Target Group Health Verification

I verified the successful health verification of the CloudOps ServiceDesk application target registered with the Application Load Balancer, confirming that the Auto Scaling EC2 instance is healthy and responding on HTTP port 80.

![AWS Application Load Balancer Target Group Health Verification](../../screenshots/01-backend/121-aws-alb-target-group-health-verification.png)

### Figure 122. AWS HTTP-to-HTTPS Redirect Verification

I verified the successful enforcement of secure application access through the AWS Application Load Balancer, confirming that HTTP requests on port 80 return an HTTP 301 permanent redirect to HTTPS on port 443.

![AWS HTTP-to-HTTPS Redirect Verification](../../screenshots/01-backend/122-aws-http-to-https-redirect-verification.png)

### Figure 123. AWS HTTPS Application Access Verification

I verified the successful secure access to the CloudOps ServiceDesk application over HTTPS, confirming an HTTP 200 OK response from the Apache web server through the Application Load Balancer.

![AWS HTTPS Application Access Verification](../../screenshots/01-backend/123-aws-https-application-access-verification.png)

### Figure 124. AWS Application Load Balancer HTTPS Certificate Verification

I recorded verification that the validated AWS Certificate Manager certificate is actively attached as the default TLS certificate to the CloudOps ServiceDesk Application Load Balancer HTTPS listener.

![AWS Application Load Balancer HTTPS Certificate Verification](../../screenshots/01-backend/124-aws-alb-https-certificate-verification.png)

### Figure 125. Terraform Post-HTTPS FinOps Shutdown Verification

I recorded controlled decommissioning of the temporary CloudOps ServiceDesk HTTPS testing infrastructure through Terraform after successful live verification, removing the Application Load Balancer and related resources while returning the Auto Scaling Group to its cost-optimized state.

![Terraform Post-HTTPS FinOps Shutdown Verification](../../screenshots/01-backend/125-terraform-post-https-finops-shutdown-verification.png)

### Figure 126. Terraform Post-HTTPS FinOps State Verification

I recorded final Terraform infrastructure consistency verification after HTTPS testing and FinOps shutdown, confirming that the deployed AWS infrastructure matches the Infrastructure as Code configuration with no pending changes.

![Terraform Post-HTTPS FinOps State Verification](../../screenshots/01-backend/126-terraform-post-https-finops-state-verification.png)

## 10. Ansible Configuration Management

### Figure 127. Ansible Localhost Connectivity Verification

I verified the successful Ansible localhost connectivity verification, confirming that the configured inventory and managed Ubuntu environment are accessible for automated infrastructure configuration and management.

![Ansible Localhost Connectivity Verification](../../screenshots/01-backend/127-ansible-localhost-connectivity-verification.png)

### Figure 128. Ansible System Verification Playbook Execution

I verified the successful execution of the Ansible system verification playbook, confirming the Ubuntu 24.04 operating system, Python 3.12.3 environment and managed host connectivity without execution failures.

![Ansible System Verification Playbook Execution](../../screenshots/01-backend/128-ansible-system-verification-playbook-execution.png)

### Figure 129. Ansible Apache Web Server Provisioning Verification

I recorded automated Apache web server installation, configuration and service management using Ansible, confirming successful execution of the Apache provisioning playbook.

![Ansible Apache Web Server Provisioning Verification](../../screenshots/01-backend/129-ansible-apache-web-server-provisioning-verification.png)

### Figure 130. Ansible Apache HTTP Response Verification

I verified the successful Apache HTTP response verification, confirming that the provisioned web server is accessible and responding to requests through the local development environment.

![Ansible Apache HTTP Response Verification](../../screenshots/01-backend/130-ansible-apache-http-response-verification.png)

### Figure 131. Ansible Apache Provisioning Idempotency Verification

I recorded Ansible Apache provisioning idempotency verification, confirming that repeated playbook execution maintains the desired configuration without introducing unnecessary infrastructure changes.

![Ansible Apache Provisioning Idempotency Verification](../../screenshots/01-backend/131-ansible-apache-provisioning-idempotency-verification.png)

### Figure 132. Ansible CloudOps Website Deployment Verification

I verified the successful deployment of the CloudOps ServiceDesk website using Ansible and Apache, confirming automated website provisioning, deployment of web assets and successful access through the local web server.

![Ansible CloudOps Website Deployment Verification](../../screenshots/01-backend/132-ansible-cloudops-website-deployment-verification.png)

## 11. Continuous Integration and Container Security

### Figure 133. Pytest Health API Automated Unit Testing Verification

I verified the successful automated Health API unit testing using Pytest, confirming application health response validation, UTC timestamp verification and mocked Celery background notification dispatch.

![Pytest Health API Automated Unit Testing Verification](../../screenshots/01-backend/133-pytest-health-api-unit-testing-verification.png)

### Figure 134. GitHub Actions CI Pipeline Execution Verification

I verified the successful execution of the CloudOps ServiceDesk Continuous Integration pipeline using GitHub Actions after configuring an isolated testing environment, confirming successful dependency installation, dependency consistency validation, Python source code validation and automated application testing.

![GitHub Actions CI Pipeline Execution Verification](../../screenshots/01-backend/134-github-actions-ci-pipeline-execution-verification.png)

### Figure 135. GitHub Actions Automated Application Testing Verification

I verified the successful execution of automated Health API unit tests within the GitHub Actions environment using Pytest, confirming successful health check response validation, timestamp validation and background notification invocation verification, with all three tests passing and no test failures.

![GitHub Actions Automated Application Testing Verification](../../screenshots/01-backend/135-github-actions-automated-application-testing-verification.png)

### Figure 136. Docker Application Image Build Verification

I verified the successful construction of the CloudOps ServiceDesk Docker application image, establishing a consistent containerized application environment in preparation for automated application delivery.

![Docker Application Image Build Verification](../../screenshots/01-backend/136-docker-application-image-build-verification.png)

### Figure 137. Docker Image Sensitive File Exclusion Verification

I verified the successful exclusion of sensitive configuration files, environment variables, development resources and unnecessary project files from the Docker application image, reducing security exposure and preventing unintended disclosure of confidential information.

![Docker Image Sensitive File Exclusion Verification](../../screenshots/01-backend/137-docker-image-sensitive-file-exclusion-verification.png)

### Figure 138. Docker Scout Initial Vulnerability Scan

I recorded the initial container security assessment using Docker Scout, identifying vulnerabilities within application dependencies and operating system packages to establish a baseline for security remediation.

![Docker Scout Initial Vulnerability Scan](../../screenshots/01-backend/138-docker-scout-initial-vulnerability-scan.png)

### Figure 139. PyJWT Authentication Security Tests Verification

I verified the successful automated validation of the PyJWT authentication implementation, including token generation, payload validation, token expiration, malformed tokens, invalid signatures, missing claims and unauthorized signing algorithms.

![PyJWT Authentication Security Tests Verification](../../screenshots/01-backend/139-pyjwt-authentication-security-tests-verification.png)

### Figure 140. Full Automated Regression Testing Verification

I verified the successful execution of the complete automated regression testing suite following authentication security improvements, confirming that all twelve authentication and Health API tests passed successfully.

![Full Automated Regression Testing Verification](../../screenshots/01-backend/140-full-automated-regression-testing-verification.png)

### Figure 141. Docker Image Rebuild After Authentication Remediation

I verified the successful reconstruction of the Docker application image following authentication dependency remediation, ensuring that the updated security implementation and application dependencies are incorporated into the containerized environment.

![Docker Image Rebuild After Authentication Remediation](../../screenshots/01-backend/141-docker-image-rebuild-after-authentication-remediation.png)

### Figure 142. Docker Scout Post-Authentication Remediation Scan

I recorded the reassessment of the Docker application image following authentication security remediation, validating the effectiveness of dependency updates and identifying remaining vulnerabilities requiring further investigation.

![Docker Scout Post-Authentication Remediation Scan](../../screenshots/01-backend/142-docker-scout-post-authentication-remediation-scan.png)

### Figure 143. Docker Security-Hardened Image Build Verification

I verified the successful construction of the security-hardened Docker application image following operating system package updates, application dependency remediation and container security configuration improvements.

![Docker Security-Hardened Image Build Verification](../../screenshots/01-backend/143-docker-security-hardened-image-build-verification.png)

### Figure 144. Docker Scout Security-Hardened Image Scan Verification

I verified the successful vulnerability assessment of the security-hardened Docker application image using Docker Scout, evaluating the effectiveness of implemented security improvements and identifying residual container security risks.

![Docker Scout Security-Hardened Image Scan Verification](../../screenshots/01-backend/144-docker-scout-security-hardened-image-scan-verification.png)

### Figure 145. Docker Runtime-Hardened Image Build Verification

I verified the successful construction of the runtime-hardened Docker application image, incorporating container security improvements and reducing unnecessary runtime components to minimize the application attack surface.

![Docker Runtime-Hardened Image Build Verification](../../screenshots/01-backend/145-docker-runtime-hardened-image-build-verification.png)

### Figure 146. Docker Scout Runtime-Hardened Image Scan Verification

I recorded the security assessment of the runtime-hardened Docker application image, validating the implemented container hardening measures and identifying remaining vulnerabilities within the application runtime environment.

![Docker Scout Runtime-Hardened Image Scan Verification](../../screenshots/01-backend/146-docker-scout-runtime-hardened-image-scan-verification.png)

### Figure 147. Docker Scout No Fixable Vulnerabilities Verification

I recorded the verification of vulnerabilities with available remediation using Docker Scout, confirming that no fixable vulnerabilities were reported within the scope of the configured vulnerability scan at the time of assessment.

Remaining vulnerabilities without available upstream security patches are acknowledged as residual security risks.

![Docker Scout No Fixable Vulnerabilities Verification](../../screenshots/01-backend/147-docker-scout-no-fixable-vulnerabilities-verification.png)

### Figure 148. Post-Security Remediation Regression Testing Verification

I verified the successful execution of automated regression testing following container security remediation, confirming that the implemented security improvements did not negatively affect the tested authentication and Health API functionality.

![Post-Security Remediation Regression Testing Verification](../../screenshots/01-backend/148-post-security-remediation-regression-testing-verification.png)

### Figure 149. Isolated Docker Testing Image Build Verification

I verified the successful construction of a dedicated Docker testing image using a separate testing Dockerfile, providing an isolated Linux-based environment for automated application testing without introducing development and testing dependencies into the application delivery image.

![Isolated Docker Testing Image Build Verification](../../screenshots/01-backend/149-isolated-docker-testing-image-build-verification.png)

### Figure 150. Linux Container Automated Regression Testing Verification

I verified the successful execution of the complete automated regression testing suite within an isolated Linux Docker container using Python and Pytest.

All twelve authentication and Health API tests passed successfully, validating application compatibility within the containerized Linux environment.

![Linux Container Automated Regression Testing Verification](../../screenshots/01-backend/150-linux-container-automated-regression-testing-verification.png)

### Figure 151. Hardened Application Container Startup Verification

I verified the successful startup of the security-hardened CloudOps ServiceDesk application container, confirming that the application initializes correctly following container security remediation and runtime configuration improvements.

![Hardened Application Container Startup Verification](../../screenshots/01-backend/151-hardened-application-container-startup-verification.png)

### Figure 152. Hardened Application Health API Verification

I verified the successful execution of the Health API within the security-hardened application container, confirming application availability and successful HTTP response following container security improvements.

![Hardened Application Health API Verification](../../screenshots/01-backend/152-hardened-application-health-api-verification.png)

### Figure 153. Hardened Application Database Connectivity Verification

I verified the successful database connectivity between the security-hardened CloudOps ServiceDesk application container and the PostgreSQL database service, validating continued database accessibility following container security and runtime configuration improvements.

![Hardened Application Database Connectivity Verification](../../screenshots/01-backend/153-hardened-application-database-connectivity-verification.png)

### Figure 154. Docker Compose Service Recovery Verification

I verified the successful recovery of the Docker Compose application environment, confirming that the containerized services can be restored and initialized correctly following service interruption and configuration adjustments.

![Docker Compose Service Recovery Verification](../../screenshots/01-backend/154-docker-compose-service-recovery-verification.png)

### Figure 155. Docker Database Schema Migration Verification

I verified the successful execution of database schema migrations using Alembic within the containerized application environment, validating database schema consistency and compatibility between the application models and PostgreSQL database.

![Docker Database Schema Migration Verification](../../screenshots/01-backend/155-docker-database-schema-migration-verification.png)

### Figure 156. Final Docker Delivery Image Build Verification

I verified the successful construction of the final security-hardened Docker application image following dependency remediation, operating system package updates, runtime hardening and application configuration improvements.

The image establishes the application packaging foundation required for the upcoming Continuous Delivery implementation.

![Final Docker Delivery Image Build Verification](../../screenshots/01-backend/156-final-docker-delivery-image-build-verification.png)

### Figure 157. Final Docker Image Sensitive File Exclusion Verification

I recorded the final verification of sensitive file exclusion from the Docker application delivery image, confirming that confidential configuration files, development resources and unnecessary project files are excluded from the packaged application environment.

![Final Docker Image Sensitive File Exclusion Verification](../../screenshots/01-backend/157-final-docker-image-sensitive-file-exclusion-verification.png)

### Figure 158. Final Docker Delivery Image Vulnerability Scan

I recorded the final vulnerability assessment of the security-hardened Docker application delivery image using Docker Scout, providing visibility into remaining security vulnerabilities following the implemented dependency remediation and container hardening measures.

![Final Docker Delivery Image Vulnerability Scan](../../screenshots/01-backend/158-final-docker-delivery-image-vulnerability-scan.png)

### Figure 159. Final Docker Image No Fixable Vulnerabilities Verification

I recorded the final verification of vulnerabilities with available security fixes within the Docker application delivery image.

The assessment confirms that no fixable vulnerabilities were reported within the scope of the configured scan at the time of verification. Remaining vulnerabilities without available upstream patches are recognized as residual security risks requiring future reassessment.

![Final Docker Image No Fixable Vulnerabilities Verification](../../screenshots/01-backend/159-final-docker-image-no-fixable-vulnerabilities-verification.png)

### Figure 160. Final Isolated Application Runtime Verification

I verified the successful execution of the final security-hardened Docker application image within an isolated containerized validation environment, confirming that the application remains operational independently of the local Python development environment.

![Final Isolated Application Runtime Verification](../../screenshots/01-backend/160-final-isolated-application-runtime-verification.png)

### Figure 161. Hardened Application Authentication Integration Verification

I verified the successful end-to-end authentication integration testing within the security-hardened Docker application environment.

The verification confirms successful user registration, user login, JWT access token generation, authenticated endpoint access and user identity validation.

The successful HTTP 403 Forbidden response also confirms that unauthorized access to administrator-protected resources is correctly restricted through Role-Based Access Control (RBAC).

![Hardened Application Authentication Integration Verification](../../screenshots/01-backend/161-hardened-application-authentication-integration-verification.png)

## 12. Continuous Delivery and Container Registries

### Figure 162. Continuous Delivery (CD)

I verified the successful implementation and execution of automated Continuous Delivery using GitHub Actions, enabling secure and consistent application packaging, container security validation and controlled application image publication following successful Continuous Integration validation.

I implemented secure Docker Hub authentication using a dedicated read-only access token stored within encrypted GitHub Actions repository secrets.

The pipeline automatically builds the CloudOps ServiceDesk Docker image, performs Trivy container vulnerability scanning, enforces the configured container security gate and publishes the validated application image to GitHub Container Registry (GHCR).

I also implemented image digest verification to establish container image integrity and traceability between the application source commit and the published container image.

#### Validation Results - Figure 162. Continuous Delivery (CD)

- GitHub Actions workflow execution: Successful.
- Workflow run number: 8.
- Source commit: 2ac5bac.
- Python application validation: Passed.
- Secure Docker Hub authentication: Passed.
- Docker Buildx initialization: Passed.
- Docker application image build: Passed.
- Trivy container vulnerability scanning: Completed.
- Container security gate enforcement: Passed.
- GitHub Container Registry authentication: Passed.
- Container image publication: Successful.
- Image integrity verification: Passed.
- Source commit traceability: Verified.
- Continuous Integration execution duration: 26 seconds.
- Continuous Delivery execution duration: 1 minute 22 seconds.
- Total pipeline execution duration: 1 minute 55 seconds.

#### Container Registry - Figure 162. Continuous Delivery (CD)

`ghcr.io/jimokunbor/cloudops-servicedesk`

![Continuous Delivery (CD)](../../screenshots/01-backend/162-Successful-Continuous-Delivery-Pipeline.png)

### Figure 163. GitHub Actions CI/CD Pipeline Architecture and Workflow

I recorded the architectural design and operational workflow of the implemented CloudOps ServiceDesk Continuous Integration and Continuous Delivery pipeline.

I developed this architecture diagram to illustrate how the application progresses from local development and source control through automated application validation, secure container image construction, vulnerability assessment, security gate enforcement and controlled container image publication.

The architecture establishes a structured and repeatable application delivery process while maintaining secure credential management, application quality assurance, container security and deployment readiness.

#### Implemented Architecture Components - Figure 163. GitHub Actions CI/CD Pipeline Architecture and Workflow

- Visual Studio Code local development environment.
- Git source control and version management.
- GitHub repository integration.
- GitHub Actions workflow automation.
- Push, pull request and manual workflow triggers.
- Python execution environment configuration.
- Application dependency installation and validation.
- Python source code syntax validation.
- Automated Pytest application testing.
- Continuous Integration validation.
- Secure Docker Hub authentication.
- Docker Buildx configuration.
- Docker application image construction.
- Trivy container vulnerability scanning.
- Container vulnerability security gate enforcement.
- Secure GitHub Container Registry authentication.
- Automated container image publication.
- Container image tagging and metadata generation.
- Published container image digest verification.
- Application source commit traceability.
- Continuous Delivery execution reporting.

#### Security Architecture - Figure 163. GitHub Actions CI/CD Pipeline Architecture and Workflow

I implemented separate authentication mechanisms for Docker Hub base image retrieval and GitHub Container Registry image publication.

Docker Hub authentication uses a dedicated read-only access token stored within encrypted GitHub Actions repository secrets, while GitHub Container Registry authentication uses the automatically provided GitHub Actions token with restricted package publication permissions.

The pipeline enforces container vulnerability security requirements before application image publication. Passing the configured security gate does not necessarily indicate the complete absence of container vulnerabilities.

#### Future Deployment Integration - Figure 163. GitHub Actions CI/CD Pipeline Architecture and Workflow

The architecture establishes the foundation for future Kubernetes orchestration, AWS production infrastructure integration, centralized monitoring, logging and production application deployment.

These deployment components remain planned milestones and are not classified as completed implementations within the current CI/CD development phase.

![GitHub Actions CI/CD Pipeline Architecture and Workflow](../../screenshots/01-backend/163-GitHub-Actions-CICD-Pipeline-Architecture.png)

### Figure 164. Terraform Amazon ECR Deployment

I provisioned the Amazon Elastic Container Registry (ECR) repository using Terraform.

![Terraform Amazon ECR Deployment](../../screenshots/01-backend/164-Terraform-Amazon-ECR-Deployment.png)

### Figure 165. Amazon ECR Private Repository Configuration

I configured a private ECR repository for storing the CloudOps ServiceDesk application image.

![Amazon ECR Private Repository Configuration](../../screenshots/01-backend/165-Amazon-ECR-Private-Repository-Configuration.png)

### Figure 166. Amazon ECR Image Lifecycle Policy

I configured an ECR lifecycle policy to manage image retention and limit unnecessary storage costs.

![Amazon ECR Image Lifecycle Policy](../../screenshots/01-backend/166-Amazon-ECR-Image-Lifecycle-Policy.png)

### Figure 167. Terraform GitHub OIDC IAM Deployment

I used Terraform to configure the AWS IAM resources required for GitHub Actions authentication through OpenID Connect (OIDC).

![Terraform GitHub OIDC IAM Deployment](../../screenshots/01-backend/167-Terraform-GitHub-OIDC-IAM-Deployment.png)

### Figure 168. AWS GitHub OIDC Identity Provider

I configured the GitHub Actions OIDC identity provider in AWS IAM to support temporary AWS credentials.

![AWS GitHub OIDC Identity Provider](../../screenshots/01-backend/168-AWS-GitHub-OIDC-Identity-Provider.png)

### Figure 169. AWS GitHub Actions IAM Trust Relationship

I configured the IAM role trust relationship for GitHub Actions to support federated authentication without long-lived AWS access keys.

![AWS GitHub Actions IAM Trust Relationship](../../screenshots/01-backend/169-AWS-GitHub-Actions-IAM-Trust-Relationship.png)

### Figure 170. AWS GitHub Actions Least-Privilege ECR Policy

I recorded the IAM permissions configuration associated with the GitHub Actions delivery role and Amazon ECR integration.

![AWS GitHub Actions Least-Privilege ECR Policy](../../screenshots/01-backend/170-AWS-GitHub-Actions-Least-Privilege-ECR-Policy.png)

### Figure 171. Successful Dual-Registry CI/CD Delivery

I recorded the GitHub Actions delivery workflow associated with application image publishing to GitHub Container Registry and Amazon ECR.

![Successful Dual-Registry CI/CD Delivery](../../screenshots/01-backend/171-Successful-Dual-Registry-CICD-Delivery.png)

### Figure 172. Amazon ECR Successful Container Image Publication

I recorded the Amazon ECR application image publication evidence as part of the dual-registry delivery milestone.

![Amazon ECR Successful Container Image Publication](../../screenshots/01-backend/172-Amazon-ECR-Successful-Container-Image-Publication.png)

### Figure 173. Non-Root Container Security Hardening

I recorded the container runtime security hardening evidence associated with the dedicated non-root application user and restricted runtime permissions.

![Non-Root Container Security Hardening](../../screenshots/01-backend/173-Non-Root-Container-Security-Hardening.png)

### Figure 174. Successful Hardened Container CI/CD Pipeline

I recorded the CI/CD workflow evidence associated with the security-hardened application container and its automated delivery process.

![Successful Hardened Container CI/CD Pipeline](../../screenshots/01-backend/174-Successful-Hardened-Container-CICD-Pipeline.png)

### Figure 175. Hardened Container Dual-Registry Delivery Verification

I recorded the delivery verification evidence associated with the hardened application image and its publication to both configured container registries.

![Hardened Container Dual-Registry Delivery Verification](../../screenshots/01-backend/175-Hardened-Container-Dual-Registry-Delivery-Verification.png)

### Figure 176. Amazon ECR Hardened Image Verification

I recorded the Amazon ECR image verification evidence associated with the hardened application delivery image.

This evidence does not independently establish final ECR vulnerability assessment or production deployment acceptance.

![Amazon ECR Hardened Image Verification](../../screenshots/01-backend/176-amazon-ecr-hardened-image-verification.png)


<!-- BEGIN GENERATED: evidence-register -->

### Figure 177. Amazon ECR Vulnerability Assessment Summary

I recorded the initial Amazon ECR vulnerability assessment of the application delivery image associated with source commit 3d78bb5 and GitHub Actions run 51598222090. The assessment reported two critical, five high and six medium vulnerabilities. This figure is a generated summary of the verified AWS CLI results.

![Amazon ECR Vulnerability Assessment Summary](../../screenshots/01-backend/177-Amazon-ECR-Vulnerability-Assessment-Summary.png)

### Figure 178. Amazon ECR Vulnerability Assessment Final Summary

I recorded the completed development-stage ECR security review, including the affected Debian packages, patch availability review and existing container security gate. I retained the identified findings as residual security risks requiring continued monitoring and remediation. Production security acceptance remains outstanding. This figure is a generated summary of the verified assessment results.

![Amazon ECR Vulnerability Assessment Final Summary](../../screenshots/01-backend/178-Amazon-ECR-Vulnerability-Assessment-final-Summary.png)

### Figure 179. Documentation Automation Pre-Commit Validation

I recorded the successful local validation of my documentation synchronisation and Git pre-commit automation. After automatically synchronising 12 outdated documentation files, I validated all 47 automated regression tests, documentation consistency and staged Git changes. The pre-commit hook completed successfully with exit code zero. Remote GitHub Actions validation remains a separate acceptance activity.

![Documentation Automation Pre-Commit Validation](../../screenshots/01-backend/179-Documentation-Automation-Pre-Commit-Validation.png)

### Figure 180. GitHub Actions Documentation CI Validation

I recorded the successful GitHub-hosted Ubuntu documentation CI execution associated with commit 0d07f5c and workflow run 51640741900. The dedicated Documentation Validation job completed successfully, confirming automated regression testing and documentation consistency validation in the remote CI environment. The existing application CI/CD workflow also completed successfully.

![GitHub Actions Documentation CI Validation](../../screenshots/01-backend/180-GitHub-Actions-Documentation-CI-Validation.png)

### Figure 181. Application Security Remediation Validation

I validated application security improvements covering secure authentication logging, active-account enforcement, JWT authentication, role-based and resource-level ticket authorization, registration security, AI endpoint protection, ticket request validation and controlled API responses. The local regression suite completed successfully with 299 application tests and 47 documentation automation tests. Dependency consistency validation also passed. Remote CI/CD validation and production security acceptance remain separate outstanding activities.

![Application Security Remediation Validation](../../screenshots/01-backend/181-Application-Security-Remediation-Validation.png)

### Figure 182. PostgreSQL Database Consistency and Migration Lifecycle Validation

I reconciled PostgreSQL database enumerations with the SQLAlchemy application models and validated the complete Alembic migration lifecycle. I verified database recovery, record-preserving migrations, unsupported status rejection, transaction rollback and database reconstruction. The original database was successfully migrated to revision 202612250001 with zero schema differences and preservation of both user records and the existing ticket record. The local regression suites completed with 299 application tests and 47 documentation automation tests passing. I also implemented automated PostgreSQL migration validation as a CI/CD quality gate. At the time of this local evidence capture, remote acceptance was pending. Remote validation subsequently completed successfully in CI/CD run 51702622468 and Documentation CI run 51702622338.

![PostgreSQL Database Consistency and Migration Lifecycle Validation](../../screenshots/01-backend/182-PostgreSQL-Database-Consistency-Validation.png)

### Figure 183. Kubernetes Multi-Node Cluster Validation

I provisioned and validated a three-node Kubernetes development cluster using Kind and Calico. All three nodes were Ready, Calico components were healthy, three networking agents and two CoreDNS replicas were available, and the configured pod network and default local storage class were verified.

![Kubernetes Multi-Node Cluster Validation](../../screenshots/01-backend/183-Kubernetes-Multi-Node-Cluster-Validation.png)

### Figure 184. Kubernetes Cross-Node Connectivity and DNS Validation

I deployed synthetic HTTP server and client workloads on separate worker nodes. Direct pod communication, ClusterIP service routing, fully qualified DNS resolution and short service name connectivity passed successfully, confirming functional internal Kubernetes networking.

![Kubernetes Cross-Node Connectivity and DNS Validation](../../screenshots/01-backend/184-Kubernetes-Cross-Node-Connectivity-and-DNS-Validation.png)

### Figure 185. Kubernetes Persistent Storage and Workload Recovery Validation

I deliberately deleted a temporary storage validation pod and verified automatic replacement by the Deployment controller. The original PersistentVolumeClaim and PersistentVolume were preserved, and the replacement pod recovered identical stored data. This demonstrates local persistent storage and pod recovery, not replicated storage or node-failure recovery.

![Kubernetes Persistent Storage and Workload Recovery Validation](../../screenshots/01-backend/185-Kubernetes-Persistent-Storage-and-Workload-Recovery-Validation.png)

### Figure 186. Kubernetes PostgreSQL Deployment and Role Validation

I validated PostgreSQL deployment, administrator and application role separation, application schema permissions, transactional data integrity and rollback through an isolated Kubernetes Job.

![Kubernetes PostgreSQL Deployment and Role Validation](../../screenshots/01-backend/186-Kubernetes-PostgreSQL-Deployment-and-Role-Validation.png)

### Figure 187. Kubernetes Alembic Database Migration Validation

I executed the initial Alembic migration lifecycle through a controlled Kubernetes Job using the immutable GHCR application image. The migration transaction committed successfully.

![Kubernetes Alembic Database Migration Validation](../../screenshots/01-backend/187-Kubernetes-Alembic-Database-Migration-Validation.png)

### Figure 188. Kubernetes PostgreSQL Persistence and Recovery Validation

I replaced the PostgreSQL Pod and verified preservation of the original persistent volume, committed recovery marker, migration revision and application records.

![Kubernetes PostgreSQL Persistence and Recovery Validation](../../screenshots/01-backend/188-Kubernetes-PostgreSQL-Persistence-and-Recovery-Validation.png)

### Figure 189. Kubernetes Redis Network Policy and Access Isolation Validation

I confirmed that Redis permitted the authorized same-namespace client while rejecting unauthorized same-namespace and cross-namespace connectivity.

![Kubernetes Redis Network Policy and Access Isolation Validation](../../screenshots/01-backend/189-Kubernetes-Redis-Network-Policy-and-Access-Isolation-Validation.png)

### Figure 190. Kubernetes Redis Persistence and Recovery Validation

I validated Redis append-only persistence using a committed synthetic recovery marker. The replacement Pod recovered the original record from the preserved persistent volume.

![Kubernetes Redis Persistence and Recovery Validation](../../screenshots/01-backend/190-Kubernetes-Redis-Persistence-and-Recovery-Validation.png)

### Figure 191. Kubernetes Celery Asynchronous Task Processing Validation

I submitted an asynchronous notification task from one Kubernetes worker node and verified execution on another node by the Celery worker, including task result retrieval from Redis.

![Kubernetes Celery Asynchronous Task Processing Validation](../../screenshots/01-backend/191-Kubernetes-Celery-Asynchronous-Task-Processing-Validation.png)

### Figure 192. Kubernetes Verified Celery Execution Architecture

This technical architecture illustration documents the verified Celery execution flow supported by Figure 191. It is an explanatory diagram, not an independent runtime screenshot.

![Kubernetes Verified Celery Execution Architecture](../../screenshots/01-backend/192-Kubernetes-Verified-Celery-Execution-Architecture.png)

### Figure 193. Kubernetes FastAPI Deployment and Dependency Validation

I deployed FastAPI from the verified GHCR image and validated non-root execution, internal HTTP availability, PostgreSQL connectivity, Redis connectivity and the application API inventory.

![Kubernetes FastAPI Deployment and Dependency Validation](../../screenshots/01-backend/193-Kubernetes-FastAPI-Deployment-and-Dependency-Validation.png)

### Figure 194. Kubernetes API Connectivity and DNS Validation

I verified cross-node FastAPI connectivity through the short Service hostname, fully qualified Kubernetes DNS name and ClusterIP address.

![Kubernetes API Connectivity and DNS Validation](../../screenshots/01-backend/194-Kubernetes-API-Connectivity-and-DNS-Validation.png)

### Figure 195. Kubernetes API Egress Validation

I verified permitted FastAPI connections to PostgreSQL and Redis while a controlled, unauthorized HTTP destination was blocked through both DNS and ClusterIP access.

![Kubernetes API Egress Validation](../../screenshots/01-backend/195-Kubernetes-API-Egress-Validation.png)

### Figure 196. Kubernetes API Functional Validation

I validated application registration, JWT authentication, all four roles, ticket ownership isolation, assignment, lifecycle transitions, dashboard accuracy and administrative deletion. Synthetic records were removed after testing.

![Kubernetes API Functional Validation](../../screenshots/01-backend/196-Kubernetes-API-Functional-Validation.png)

### Figure 197. Kubernetes Nginx Validation

I validated Nginx reverse proxy routing from an independent Kubernetes client, matching direct and proxied OpenAPI responses and preserving application authentication requirements.

![Kubernetes Nginx Validation](../../screenshots/01-backend/197-Kubernetes-Nginx-Validation.png)

### Figure 198. Kubernetes Ingress Validation

I verified local HTTP access through Traefik, the ExternalName Service, Nginx and FastAPI. Unregistered hostnames, ambiguous headers and encoded reserved path characters were rejected.

![Kubernetes Ingress Validation](../../screenshots/01-backend/198-Kubernetes-Ingress-Validation.png)

### Figure 199. Kubernetes Ingress Network Isolation

I verified that Traefik could reach the Kubernetes API and Nginx while direct connectivity to PostgreSQL, Redis and FastAPI was blocked in the tested scenarios.

![Kubernetes Ingress Network Isolation](../../screenshots/01-backend/199-Kubernetes-Ingress-Network-Isolation.png)

### Figure 200. Kubernetes Nginx Network Isolation

I verified that Nginx could reach FastAPI while direct access to PostgreSQL, Redis and the Kubernetes API was blocked. Normal application connectivity remained available afterward.

![Kubernetes Nginx Network Isolation](../../screenshots/01-backend/200-Kubernetes-Nginx-Network-Isolation.png)

### Figure 201. Kubernetes Health Probe Validation

I validated startup, readiness and liveness probe behaviour using an isolated workload. Readiness failure removed the unhealthy endpoint without restarting the container, while liveness failure triggered automatic container recovery within an observed 54.75 seconds.

![Kubernetes Health Probe Validation](../../screenshots/01-backend/201-Kubernetes-Health-Probe-Validation.png)

### Figure 202. Kubernetes Resource Limit Validation

I verified CPU and memory requests and runtime limits across FastAPI, Celery, Nginx, PostgreSQL, Redis and Traefik. Resource enforcement was verified through runtime cgroup values.

![Kubernetes Resource Limit Validation](../../screenshots/01-backend/202-Kubernetes-Resource-Limit-Validation.png)

### Figure 203. Kubernetes Application Self-Healing Validation

I performed a controlled FastAPI Pod deletion and verified automatic workload replacement within an observed 8.49 seconds, with application connectivity and persistent storage preserved.

![Kubernetes Application Self-Healing Validation](../../screenshots/01-backend/203-Kubernetes-Application-Self-Healing-Validation.png)

### Figure 204. Kubernetes Horizontal Scaling Validation

I increased the FastAPI deployment from one to two replicas and verified cross-node request distribution. All 40 HTTP requests succeeded, with 21 and 19 requests processed by the respective replicas.

![Kubernetes Horizontal Scaling Validation](../../screenshots/01-backend/204-Kubernetes-Horizontal-Scaling-Validation.png)

### Figure 205. Kubernetes Kubelet TLS Validation

I enabled kubelet serving certificate bootstrap and performed controlled certificate request verification and approval. All three nodes established trusted TLS connections without disabling certificate verification or recreating the cluster.

![Kubernetes Kubelet TLS Validation](../../screenshots/01-backend/205-Kubernetes-Kubelet-TLS-Validation.png)

### Figure 206. Kubernetes Metrics Server Validation

I deployed Metrics Server v0.9.2 using a pinned container image and verified CPU and memory metrics for all three nodes and seven application and ingress Pods. Kubelet and aggregated API TLS verification remained enabled.

![Kubernetes Metrics Server Validation](../../screenshots/01-backend/206-Kubernetes-Metrics-Server-Validation.png)

### Figure 207. Kubernetes HPA Validation

I configured CPU-based Horizontal Pod Autoscaling with two to four replicas and a 60 percent utilisation target. A controlled load test completed 35,004 successful requests with no failures, demonstrating automatic scale-up from two to four replicas and subsequent scale-down to two.

![Kubernetes HPA Validation](../../screenshots/01-backend/207-Kubernetes-HPA-Validation.png)

### Figure 208. Kubernetes Scheduling and PDB Validation

I configured topology spread constraints and a Pod Disruption Budget. One voluntary eviction was accepted, while a second dry-run eviction was rejected. The affected replica was automatically replaced within an observed 7.60 seconds.

![Kubernetes Scheduling and PDB Validation](../../screenshots/01-backend/208-Kubernetes-Scheduling-and-PDB-Validation.png)

### Figure 209. Kubernetes Rolling Update and Rollback Validation

I performed a controlled Pod-template update from revision 2 to revision 3 without changing the application image. Native rollback restored the original template as revision 4 within an observed 24.81 seconds, with at least two available replicas and two ready Service endpoints throughout the sampled rollback.

![Kubernetes Rolling Update and Rollback Validation](../../screenshots/01-backend/209-Kubernetes-Rolling-Update-and-Rollback-Validation.png)

### Figure 210. Kubernetes Availability Failure Investigation

I investigated a transient HTTP 502 response during controlled Pod eviction under sustained traffic. The initial test completed 2,399 of 2,400 requests successfully, achieving 99.9583 percent observed availability but failing the strict zero-error criterion. Nginx recorded an upstream connection failure during termination.

![Kubernetes Availability Failure Investigation](../../screenshots/01-backend/210-Kubernetes-Availability-Failure-Investigation.png)

### Figure 211. Kubernetes Load and Availability Validation

I introduced a 10-second native PreStop delay and a 40-second termination grace period, then repeated the original load test. All 2,400 requests succeeded through Traefik, Nginx and FastAPI during controlled Pod eviction and recovery. Observed recovery took 7.18 seconds, with P95 latency of 5.17 milliseconds. The result represents local test conditions, not a production SLA.

![Kubernetes Load and Availability Validation](../../screenshots/01-backend/211-Kubernetes-Load-and-Availability-Validation.png)

<!-- END GENERATED: evidence-register -->

## 13. Planned Work and Pending Validation

<!-- BEGIN GENERATED: current-status -->

I have registered 211 technical evidence records, covering Figures 1-211.

The next available evidence number is 212.

### Current Validation Status

- **Amazon Elastic Container Registry:** Accepted with residual risk (development scope).
- **Enterprise Documentation Reconstruction:** In progress.
- **Kubernetes, Helm and Argo CD:** In progress.
- **AWS Cost Management and FinOps:** Validated.
- **Automated Documentation Synchronisation:** Validated.
- **Application Security Remediation:** Validated.
- **Database Consistency Remediation:** Validated.

### Outstanding Validation and Planned Work

- Continued vulnerability monitoring and remediation.
- Production security acceptance.
- Ongoing confidentiality review of remaining historical evidence.
- Advanced workload security and policy validation.
- Helm packaging and release validation.
- Argo CD, GitOps and CI/CD integration.
- Ongoing cloud cost review.
- Production cost forecasting and validation.

I continue to follow the established project roadmap for planned implementation activities.

I only record milestones as completed when their implementation and validation have been confirmed.

<!-- END GENERATED: current-status -->

## 14. Screenshot Standards

- Capture relevant, readable evidence after validation.
- Retain the original evidence number and use consistent filenames.
- Explain what was verified and distinguish historical state from current state.
- Exclude passwords, tokens, secret keys and other sensitive values.

## 15. Related Documentation

- [Project Status](15-Project-Status.md)
- [Roadmap](16-Roadmap.md)
- [Getting Started](17-Getting-Started.md)

## 16. Revision History

| Version | Description |
| ---------- | ------------- |
| 1.0 | Initial screenshots documentation created. |
| 1.1 | Backend Foundation screenshots added. |
| 1.2 | Added Docker Compose, Docker Desktop, PostgreSQL database, Swagger through Nginx and Nginx reverse proxy screenshots. |
| 1.3 | Added Health API documentation and FastAPI Health Endpoint screenshots. |
| 1.4 | Added Docker Health Check, Structured Logging, Environment Configuration, Redis Integration, Celery Background Processing and Docker Multi-Container Platform screenshots. |
| 1.5 | Added AI Module Import Verification, AI API Documentation, AI Runtime Verification and AI Service Testing screenshots. |
| 1.6 | Added Terraform Project Structure, Terraform Installation Verification, AWS CLI Installation Verification, Terraform Initialization, Terraform Validation, Terraform Formatting and Terraform Execution Plan screenshots. |
| 1.7 | Added Terraform Provider configuration, Terraform variables, local values, Virtual Private Cloud (VPC), public and private subnets, Internet Gateway, NAT Gateway, public and private route tables, Security Groups, Amazon EC2 deployment and CloudOps ServiceDesk web application deployment screenshots. |
| 1.8 | Added Application Load Balancer deployment, Application Load Balancer verification, DNS verification, Target Group health verification, Listener verification, Launch Template creation, Auto Scaling Group deployment, Launch Template verification, Auto Scaling Group verification, Auto Scaling instance verification and Auto Scaling Target Group health verification screenshots. |
| 1.9 | Added Amazon S3 Terraform Plan, Amazon S3 deployment, Amazon S3 bucket verification, Amazon S3 versioning verification and Amazon S3 server-side encryption verification screenshots. |
| 2.0 | Added Amazon RDS PostgreSQL deployment, database verification, connectivity and security verification, configuration verification and Terraform outputs screenshots. |
| 2.1 | Added AWS Secrets Manager deployment, verification, secret version, secret value and Terraform outputs verification screenshots. |
| 2.2 | Added AWS Systems Manager (SSM) deployment, EC2 IAM role verification, AmazonSSMManagedInstanceCore policy verification, managed nodes verification and Session Manager verification screenshots. |
| 2.3 | Added Amazon S3 Gateway VPC Endpoint deployment, endpoint verification, Amazon VPC Peering deployment, peering verification and route table verification screenshots. |
| 2.4 | Added Amazon Route 53 deployment, Hosted Zone verification, Alias record verification, Name Server (NS) record verification and Start of Authority (SOA) record verification screenshots. |
| 2.5 | Added AWS Certificate Manager Terraform deployment, successful ACM certificate DNS validation and Amazon Route 53 domain access verification screenshots. |
| 2.6 | Added Terraform-managed AWS monthly cost budget deployment, AWS Budget configuration verification and budget notification email verification screenshots. |
| 2.7 | Added AWS Cost Explorer service cost analysis, encrypted RDS recovery snapshot creation and verification, Terraform-managed RDS decommissioning, post-decommission recovery verification, post-optimization AWS cost analysis and final Terraform infrastructure consistency verification screenshots. |
| 2.8 | Added AWS Budget forecasted cost alert verification, demonstrating successful automatic notification when the configured forecasted cost threshold was exceeded. |
| 2.9 | Added Terraform HTTPS infrastructure deployment, Application Load Balancer target health, HTTP-to-HTTPS redirect, secure HTTPS application access and ACM certificate attachment verification screenshots. |
| 2.10 | Added Terraform post-HTTPS FinOps shutdown and final infrastructure consistency verification, demonstrating controlled decommissioning of temporary testing resources and restoration of the cost-optimized infrastructure state. |
| 2.11 | Added Ansible localhost connectivity, system verification, Apache web server provisioning, HTTP response, provisioning idempotency and CloudOps ServiceDesk website deployment verification screenshots. |
| 2.12 | Added local automated Health API unit testing verification using Pytest, confirming successful health check response, timestamp and background notification invocation validation. |
| 2.13 | Added GitHub Actions CI pipeline execution and automated application testing verification screenshots, demonstrating successful isolated testing environment configuration, dependency validation, Python source code validation and successful execution of all three Health API unit tests within the GitHub Actions environment. |
| 2.14 | Added Docker application image construction, sensitive file exclusion, Docker Scout vulnerability assessments, PyJWT authentication security remediation, automated regression testing, operating system package updates, container security hardening, runtime hardening, fixable vulnerability verification, isolated Docker testing, Linux container regression testing, hardened application startup, Health API validation, PostgreSQL connectivity, Docker Compose service recovery, Alembic database schema migrations, final Docker delivery image validation, isolated application runtime verification and end-to-end authentication integration verification screenshots. These additions demonstrate successful container security remediation and application validation in preparation for Continuous Delivery, while acknowledging residual vulnerabilities without available upstream security patches. |
| 2.15 | Added successful GitHub Actions Continuous Delivery execution evidence and the CloudOps ServiceDesk CI/CD pipeline architecture and workflow diagram. These additions demonstrate automated application validation, secure Docker Hub authentication, Docker Buildx configuration, container image construction, Trivy vulnerability scanning, container security gate enforcement, secure GitHub Container Registry authentication, automated container image publication, image tagging, image digest verification and source commit traceability. The architecture establishes the foundation for future Kubernetes orchestration, AWS production infrastructure integration, monitoring, centralized logging and production deployment. |
| 2.15 (documentation review) | Reconstructed the evidence register, corrected screenshot paths and recorded ECR and OIDC configuration evidence through Figure 169. Formal AWS delivery phase acceptance remains pending. |
| 2.16 | Added Figures 170-176 covering GitHub Actions IAM permissions, dual-registry CI/CD delivery, Amazon ECR image publication, non-root container security hardening and hardened image delivery verification. Final visual evidence review and ECR vulnerability acceptance remain pending. |
| 2.17 | Added Figures 177-178 covering the Amazon ECR vulnerability assessment, development-stage security review and residual security risks. Production security acceptance remains outstanding. |
| 2.18 | Added Figure 179 documenting automatic pre-commit documentation synchronisation, successful execution of 47 regression tests and local Git commit readiness. |
| 2.19 | Added Figure 180 documenting successful remote GitHub Actions documentation CI execution, regression testing and documentation consistency validation. |
| 2.20 | Added Figure 181 documenting application security remediation, centralized authorization, secure authentication and registration, AI and ticket API protection, and successful local execution of 299 application tests and 47 documentation regression tests. |
| 2.21 | Added Figure 182 documenting PostgreSQL database consistency remediation, backup and recovery validation, complete Alembic migration lifecycle testing, record preservation, automated PostgreSQL migration validation and successful execution of 299 application tests and 47 documentation regression tests. |
| 2.22 | Added Figures 183-185 documenting local Kubernetes Foundations validation, multi-node Kind provisioning, Calico networking, cross-node connectivity, internal DNS, persistent storage and automatic workload recovery. Production deployment and remote repository validation remain outstanding. |
| 2.23 | Recorded successful remote repository CI/CD acceptance associated with Kubernetes Foundations commit d1c8296. Figures 183-185 remain local Kubernetes implementation evidence. No additional screenshot was required. |
| 2.24 | Added Figures 186-200 documenting local CloudOps ServiceDesk Kubernetes deployment, PostgreSQL migrations and persistence, Redis networking and recovery, Celery asynchronous processing, FastAPI functional validation, Nginx reverse proxy operation, Traefik Ingress and targeted network isolation. Figure 192 is a supporting technical architecture illustration. Remote repository and production acceptance remain outstanding. |
| 2.25 | Recorded successful remote repository CI/CD acceptance of PLT-002 implementation commit dac2c9b. Figures 186-200 remain local Kubernetes deployment evidence. No additional screenshot was required. Production acceptance remains outstanding. |
| 2.26 | Added Figures 201-211 documenting locally validated Kubernetes reliability and scalability under PLT-003. Evidence includes health probes, resource enforcement, self-healing, horizontal scaling, trusted kubelet certificates, Metrics Server, HPA, scheduling, disruption budgets, rolling updates, rollback, availability failure investigation and successful graceful termination remediation. Production acceptance and remote repository validation remain outstanding. |
| 2.27 | Recorded successful remote repository CI/CD acceptance of PLT-003 implementation commit 5ee2b61. Figures 201-211 remain local Kubernetes reliability and scalability evidence. No additional screenshot was required. Production acceptance remains outstanding. |

## 17. Document Status

Actively maintained.
