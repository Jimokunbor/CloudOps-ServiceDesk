## 6.13 AI Module Import Verification

**Purpose**

Demonstrates successful integration of the Artificial Intelligence module into the CloudOps ServiceDesk application. The screenshot confirms that the AI service imports successfully without errors, verifying that the enterprise AI architecture has been correctly configured and is available for use by the application.

**Screenshot**

![AI Module Import Verification](../../screenshots/01-backend/17-ai-module-import-verification.png)

---

## 6.14 AI API Documentation

**Purpose**

Demonstrates successful registration of the Artificial Intelligence service within the automatically generated OpenAPI (Swagger UI) documentation. The screenshot confirms that the AI module exposes dedicated endpoints for ticket classification, ticket summarization and priority recommendation as part of the enterprise REST API.

**Screenshot**

![AI Swagger UI](../../screenshots/01-backend/18-ai-swagger-ui.png)

---

## 6.15 AI Runtime Verification

**Purpose**

Demonstrates successful runtime integration of the Artificial Intelligence service with the CloudOps ServiceDesk platform. The screenshot confirms that the FastAPI application, Celery worker and AI service initialize correctly during application startup, verifying that the AI service layer is fully operational within the enterprise application.

**Screenshot**

![AI Runtime Verification](../../screenshots/01-backend/19-ai-runtime-verification.png)

---

## 6.16 AI Service Testing

**Purpose**

Demonstrates successful testing of the CloudOps ServiceDesk Artificial Intelligence service through the Swagger UI. The screenshot confirms that the AI module is fully integrated into the application and exposes ticket classification, ticket summarization and priority recommendation endpoints. It also verifies successful execution of all three AI requests and their JSON responses, demonstrating that the internal AI service layer is operational and prepared for future integration with external Large Language Model (LLM) providers.

**Screenshot**

![AI Service Testing](../../screenshots/01-backend/20-ai-service-testing.png)

---

## 6.17 Terraform Project Structure

**Purpose**

Demonstrates the professional Terraform project structure adopted for the CloudOps ServiceDesk infrastructure. The screenshot confirms the organization of Terraform configuration files, reusable modules, environment directories and supporting scripts, following Infrastructure as Code (IaC) best practices for enterprise cloud deployments.

**Screenshot**

![Terraform Project Structure](../../screenshots/01-backend/21-terraform-project-structure.png)

---

## 6.18 Terraform Installation Verification

**Purpose**

Demonstrates successful installation and verification of Terraform on the local development environment. The screenshot confirms that Terraform is correctly installed and accessible from the command line, providing the foundation for infrastructure provisioning and management.

**Screenshot**

![Terraform Installation Verification](../../screenshots/01-backend/22-terraform-installation-verification.png)

---

## 6.19 AWS CLI Installation Verification

**Purpose**

Demonstrates successful installation and configuration of the AWS Command Line Interface (AWS CLI). The screenshot confirms that the AWS CLI is installed correctly and available for authenticating and interacting with AWS services from the local development environment.

**Screenshot**

![AWS CLI Installation Verification](../../screenshots/01-backend/23-aws-cli-installation-verification.png)

---

## 6.20 Terraform Initialization

**Purpose**

Demonstrates successful initialization of the Terraform working directory. The screenshot confirms that Terraform downloaded the required provider plugins, initialized the backend configuration and prepared the project for infrastructure provisioning.

**Screenshot**

![Terraform Initialization](../../screenshots/01-backend/24-terraform-initialization.png)

---

## 6.21 Terraform Validation

**Purpose**

Demonstrates successful validation of the Terraform configuration. The screenshot confirms that all Terraform configuration files are syntactically correct and free from validation errors, ensuring that the infrastructure definition is ready for planning and deployment.

**Screenshot**

![Terraform Validation](../../screenshots/01-backend/25-terraform-validation.png)

---

## 6.22 Terraform Formatting

**Purpose**

Demonstrates successful formatting of the Terraform configuration using HashiCorp's official formatting standard. The screenshot confirms that the infrastructure code follows a consistent and professional coding style across all Terraform configuration files.

**Screenshot**

![Terraform Formatting](../../screenshots/01-backend/26-terraform-formatting.png)

---

## 6.23 Terraform Execution Plan

**Purpose**

Demonstrates successful execution of the Terraform planning phase. The screenshot confirms that Terraform compared the current configuration with the AWS environment and generated an execution plan, verifying that the infrastructure state matches the configuration before deployment.

**Screenshot**

![Terraform Execution Plan](../../screenshots/01-backend/27-terraform-plan.png)

---

**## 6.24 Terraform Provider Verification**

**Purpose**

Demonstrates successful configuration and verification of the Terraform AWS provider. The screenshot confirms that Terraform is correctly configured to authenticate and communicate with Amazon Web Services, establishing the foundation for Infrastructure as Code (IaC) deployments.

**Screenshot**

![Terraform Provider Verification](../../screenshots/01-backend/28-terraform-provider-verification.png)

---

**## 6.25 Terraform Variables Verification**

**Purpose**

Demonstrates successful implementation of reusable Terraform input variables. The screenshot confirms that project configuration values have been centralized, improving infrastructure flexibility, consistency and maintainability across the CloudOps ServiceDesk project.

**Screenshot**

![Terraform Variables Verification](../../screenshots/01-backend/29-terraform-variables-verification.png)

---

**## 6.26 Terraform Local Values**

**Purpose**

Demonstrates successful implementation of Terraform local values. The screenshot confirms that reusable project naming conventions and common configuration values have been centralized, reducing code duplication while improving readability and maintainability.

**Screenshot**

![Terraform Local Values](../../screenshots/01-backend/30-terraform-local-values.png)

---

**## 6.27 Virtual Private Cloud (VPC) Terraform Plan**

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the Virtual Private Cloud (VPC). The screenshot confirms that Terraform identified the required networking resources and generated an execution plan for review prior to infrastructure deployment.

**Screenshot**

![Terraform VPC Plan](../../screenshots/01-backend/31-vpc-terraform-plan.png)

---

**## 6.28 Virtual Private Cloud (VPC) Deployment**

**Purpose**

Demonstrates successful deployment of the Virtual Private Cloud (VPC) using Terraform. The screenshot confirms that the networking infrastructure was provisioned successfully within the AWS environment.

**Screenshot**

![VPC Deployment Success](../../screenshots/01-backend/32-vpc-deployment-success.png)

---

**## 6.29 AWS VPC Verification**

**Purpose**

Demonstrates successful verification of the deployed Virtual Private Cloud within the AWS Management Console. The screenshot confirms that the VPC was created successfully with the expected configuration and is ready to host cloud infrastructure resources.

**Screenshot**

![AWS VPC Verification](../../screenshots/01-backend/33-vpc-aws-console-verification.png)

---

**## 6.30 VPC Resource Tags**

**Purpose**

Demonstrates successful implementation of standardized resource tagging for the Virtual Private Cloud. The screenshot confirms that consistent naming and tagging conventions have been applied to support infrastructure organization, governance and lifecycle management.

**Screenshot**

![VPC Resource Tags](../../screenshots/01-backend/34-vpc-resource-tags.png)

---

**## 6.31 Public Subnets Terraform Plan**

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the public subnets. The screenshot confirms that Terraform identified the required subnet resources and generated the expected infrastructure execution plan.

**Screenshot**

![Public Subnets Plan](../../screenshots/01-backend/35-public-subnets-plan.png)

---

**## 6.32 Public Subnets Deployment**

**Purpose**

Demonstrates successful deployment of the public subnets using Terraform. The screenshot confirms that the public networking infrastructure was provisioned successfully across multiple Availability Zones.

**Screenshot**

![Public Subnets Apply](../../screenshots/01-backend/36-public-subnets-apply.png)

---

**## 6.33 Public Subnet 1 Verification**

**Purpose**

Demonstrates successful verification of the first public subnet within the AWS Management Console. The screenshot confirms that the subnet has been created successfully with the expected network configuration.

**Screenshot**

![Public Subnet 1 Verification](../../screenshots/01-backend/37-public-subnet-1-aws-verification.png)

---

**## 6.34 Public Subnet 2 Verification**

**Purpose**

Demonstrates successful verification of the second public subnet within the AWS Management Console. The screenshot confirms that the subnet was provisioned successfully to provide high availability within the cloud infrastructure.

**Screenshot**

![Public Subnet 2 Verification](../../screenshots/01-backend/38-public-subnet-2-aws-verification.png)

---

**## 6.35 Private Subnets Terraform Plan**

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the private subnets. The screenshot confirms that Terraform generated the expected execution plan for the private networking infrastructure.

**Screenshot**

![Private Subnets Plan](../../screenshots/01-backend/39-private-subnets-plan.png)

---

**## 6.36 Private Subnets Deployment**

**Purpose**

Demonstrates successful deployment of the private subnets using Terraform. The screenshot confirms that isolated networking resources were provisioned successfully for secure backend services.

**Screenshot**

![Private Subnets Deployment](../../screenshots/01-backend/40-private-subnets-created.png)

---

**## 6.37 Private Subnet 1 Verification**

**Purpose**

Demonstrates successful verification of the first private subnet within the AWS Management Console. The screenshot confirms that the subnet was created successfully for hosting private infrastructure resources.

**Screenshot**

![Private Subnet 1 Verification](../../screenshots/01-backend/41-private-subnet-1.png)

---

**## 6.38 Private Subnet 2 Verification**

**Purpose**

Demonstrates successful verification of the second private subnet within the AWS Management Console. The screenshot confirms that the subnet was provisioned successfully to support highly available private workloads.

**Screenshot**

![Private Subnet 2 Verification](../../screenshots/01-backend/42-private-subnet-2.png)

---

**## 6.39 Internet Gateway Terraform Plan**

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the Internet Gateway. The screenshot confirms that Terraform identified the required internet connectivity resource prior to deployment.

**Screenshot**

![Internet Gateway Plan](../../screenshots/01-backend/43-internet-gateway-plan.png)

---

**## 6.40 Internet Gateway Deployment**

**Purpose**

Demonstrates successful deployment of the Internet Gateway using Terraform. The screenshot confirms that outbound internet connectivity was successfully established for public cloud resources.

**Screenshot**

![Internet Gateway Deployment](../../screenshots/01-backend/44-internet-gateway-created.png)

---

**## 6.41 Internet Gateway Verification**

**Purpose**

Demonstrates successful verification of the deployed Internet Gateway within the AWS Management Console. The screenshot confirms that the gateway has been correctly attached to the CloudOps ServiceDesk Virtual Private Cloud.

**Screenshot**

![Internet Gateway Verification](../../screenshots/01-backend/45-internet-gateway-verification.png)

---

**## 6.42 Public Route Table Terraform Plan**

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the public route table. The screenshot confirms that Terraform generated the expected routing configuration for internet-facing resources.

**Screenshot**

![Public Route Table Plan](../../screenshots/01-backend/46-public-route-table-terraform-plan.png)

---

**## 6.43 Public Route Table Deployment**

**Purpose**

Demonstrates successful deployment of the public route table using Terraform. The screenshot confirms that internet routing was configured successfully for the public subnets.

**Screenshot**

![Public Route Table Deployment](../../screenshots/01-backend/47-public-route-table-terraform-created.png)

---

**## 6.44 Public Route Table Verification**

**Purpose**

Demonstrates successful verification of the public route table within the AWS Management Console. The screenshot confirms that public routing has been configured correctly to support internet connectivity.

**Screenshot**

![Public Route Table Verification](../../screenshots/01-backend/48-public-route-table-verification.png)

---

**## 6.45 Private Route Table Terraform Plan**

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the private route table. The screenshot confirms that Terraform generated the required routing configuration for private network resources.

**Screenshot**

![Private Route Table Plan](../../screenshots/01-backend/49-terraform-private-route-table-plan.png)

---

**## 6.46 Private Route Table Deployment**

**Purpose**

Demonstrates successful deployment of the private route table using Terraform. The screenshot confirms that secure routing for private infrastructure resources was provisioned successfully.

**Screenshot**

![Private Route Table Deployment](../../screenshots/01-backend/50-terraform-private-route-table-apply.png)

---

**## 6.47 Private Route Table Verification**

**Purpose**

Demonstrates successful verification of the private route table within the AWS Management Console. The screenshot confirms that private routing has been configured correctly for isolated cloud resources.

**Screenshot**

![Private Route Table Verification](../../screenshots/01-backend/51-aws-private-route-table-verification.png)

---

**## 6.48 NAT Gateway Terraform Plan**

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the NAT Gateway. The screenshot confirms that Terraform identified the required outbound networking resources prior to deployment.

**Screenshot**

![NAT Gateway Plan](../../screenshots/01-backend/52-nat-gateway-terraform-plan.png)

---

**## 6.49 NAT Gateway Deployment**

**Purpose**

Demonstrates successful deployment of the NAT Gateway using Terraform. The screenshot confirms that secure outbound internet connectivity was successfully provisioned for resources located within the private subnets.

**Screenshot**

![NAT Gateway Deployment](../../screenshots/01-backend/53-nat-gateway-terraform-apply.png)

---

**## 6.50 NAT Gateway Verification**

**Purpose**

Demonstrates successful verification of the deployed NAT Gateway within the AWS Management Console. The screenshot confirms that the gateway is operational and ready to provide outbound internet access for private cloud resources.

**Screenshot**

![NAT Gateway Verification](../../screenshots/01-backend/54-nat-gateway-verification.png)

---

**## 6.51 Security Groups Terraform Plan**

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the Security Groups. The screenshot confirms that Terraform identified the required firewall rules protecting the cloud infrastructure.

**Screenshot**

![Security Groups Plan](../../screenshots/01-backend/55-terraform-security-groups-plan.png)

---

**## 6.52 Security Groups Deployment**

**Purpose**

Demonstrates successful deployment of the Security Groups using Terraform. The screenshot confirms that network access control rules were successfully provisioned for the CloudOps ServiceDesk infrastructure.

**Screenshot**

![Security Groups Deployment](../../screenshots/01-backend/56-terraform-security-groups-deployment.png)

---

**## 6.53 Web Security Group Verification**

**Purpose**

Demonstrates successful verification of the Web Server Security Group within the AWS Management Console. The screenshot confirms that the required inbound HTTP and SSH rules were configured correctly to allow secure administrative access and public web traffic.

**Screenshot**

![Web Security Group Verification](../../screenshots/01-backend/57-aws-web-security-group-verification.png)

---

**## 6.54 PostgreSQL Security Group Verification**

**Purpose**

Demonstrates successful verification of the PostgreSQL database Security Group within the AWS Management Console. The screenshot confirms that database connectivity has been restricted according to the planned infrastructure security design.

**Screenshot**

![PostgreSQL Security Group Verification](../../screenshots/01-backend/58-aws-postgresql-security-group-verification.png)

---

**## 6.55 AWS Security Groups Verification**

**Purpose**

Demonstrates successful verification of all deployed Security Groups within the AWS Management Console. The screenshot confirms that the infrastructure firewall configuration has been successfully applied across the CloudOps ServiceDesk environment.

**Screenshot**

![AWS Security Groups Verification](../../screenshots/01-backend/59-aws-all-security-group-verification.png)

---

**## 6.56 EC2 Deployment Terraform Plan**

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the Amazon EC2 web server. The screenshot confirms that Terraform generated the expected execution plan for the compute infrastructure.

**Screenshot**

![EC2 Deployment Plan](../../screenshots/01-backend/60-terraform-ec2-deployment-plan.png)

---

**## 6.57 EC2 Deployment**

**Purpose**

Demonstrates successful deployment of the Amazon EC2 web server using Terraform. The screenshot confirms that the compute instance, IAM role and associated cloud resources were provisioned successfully.

**Screenshot**

![EC2 Deployment Complete](../../screenshots/01-backend/61-terraform-ec2-deployment-complete.png)

---

**## 6.58 EC2 Web Server Verification**

**Purpose**

Demonstrates successful verification of the deployed EC2 web server within the AWS Management Console. The screenshot confirms that the instance is running successfully with the expected networking configuration, IAM role, security group and public connectivity.

**Screenshot**

![EC2 Web Server Verification](../../screenshots/01-backend/62-ec2-web-server-verification.png)

---

**## 6.59 CloudOps ServiceDesk Web Application Deployment**

**Purpose**

Demonstrates successful deployment of the CloudOps ServiceDesk web application on the Amazon EC2 web server. The screenshot confirms that Apache was configured successfully through Terraform User Data and automatically serves the CloudOps ServiceDesk landing page.

**Screenshot**

![CloudOps ServiceDesk Web Application](../../screenshots/01-backend/63-cloudops-servicedesk-web-application-deployment.png)

---

**## 6.60 CloudOps ServiceDesk Public Access Verification**

**Purpose**

Demonstrates successful end-to-end deployment of the CloudOps ServiceDesk infrastructure. The screenshot confirms that the application is publicly accessible through the EC2 public IP address, validating the successful configuration of the VPC, public subnet, Internet Gateway, route tables, Security Groups, EC2 instance, Apache web server and Terraform Infrastructure as Code deployment.

**Screenshot**

![CloudOps ServiceDesk Public Access Verification](../../screenshots/01-backend/64-cloudops-servicedesk-web-application-public-access.png)

---

## 6.61 Application Load Balancer Terraform Deployment

**Purpose**

Demonstrates successful execution of the Terraform deployment for the Application Load Balancer (ALB). The screenshot confirms that Terraform successfully provisioned the Application Load Balancer, Target Group, Target Group Attachment and HTTP Listener within the CloudOps ServiceDesk AWS infrastructure.

**Screenshot**

![Application Load Balancer Terraform Deployment](../../screenshots/01-backend/65-Application-Load-Balancer-apply.png)

---

## 6.62 Application Load Balancer Deployment Verification

**Purpose**

Demonstrates successful verification of the deployed Application Load Balancer within the AWS Management Console. The screenshot confirms that the Application Load Balancer is active, internet-facing, associated with the correct Virtual Private Cloud (VPC), deployed across multiple Availability Zones and configured with the expected resource tags.

**Screenshot**

![Application Load Balancer Deployment Verification](../../screenshots/01-backend/66-Application-Load-Balancer-Deployment-Completed.png)

---

## 6.63 Application Load Balancer DNS Verification

**Purpose**

Demonstrates successful verification of the public Domain Name System (DNS) endpoint assigned to the Application Load Balancer. The screenshot confirms that AWS generated a public DNS name, providing a single entry point through which users can access the CloudOps ServiceDesk web application.

**Screenshot**

![Application Load Balancer DNS Verification](../../screenshots/01-backend/67-Application-Load-Balancer-DNS-Verification.png)

---

## 6.64 Target Group Health Verification

**Purpose**

Demonstrates successful verification of the Application Load Balancer Target Group. The screenshot confirms that the registered Amazon EC2 web server passed the configured health checks and is reported as healthy, verifying that the Application Load Balancer can successfully route client requests to the backend web server.

**Screenshot**

![Target Group Health Verification](../../screenshots/01-backend/68-Target-Group-Health-Verification.png)

---

## 6.65 Application Load Balancer Listener Verification

**Purpose**

Demonstrates successful verification of the HTTP Listener configured for the Application Load Balancer. The screenshot confirms that the listener is configured to receive HTTP requests on port 80 and forward incoming traffic to the CloudOps ServiceDesk Target Group, completing the Application Load Balancer request routing configuration.

**Screenshot**

![Application Load Balancer Listener Verification](../../screenshots/01-backend/69-Application-Load-Balancer-Listener.png)

---

## 6.66 Auto Scaling Group Terraform Plan

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the Launch Template and Auto Scaling Group. The screenshot confirms that Terraform generated the required execution plan for the Auto Scaling infrastructure, allowing the planned resources to be reviewed before deployment.

**Screenshot**

![Auto Scaling Group Terraform Plan](../../screenshots/01-backend/70-auto-scaling-group-terraform-plan.png)

---

## 6.67 Auto Scaling Group Deployment

**Purpose**

Demonstrates successful deployment of the Launch Template and Auto Scaling Group using Terraform. The screenshot confirms that Terraform provisioned both resources successfully and completed the deployment without errors.

**Screenshot**

![Auto Scaling Group Deployment](../../screenshots/01-backend/71-auto-scaling-group-deployment.png)

---

## 6.68 Launch Template Verification

**Purpose**

Demonstrates successful verification of the Launch Template within the AWS Management Console. The screenshot confirms that the Launch Template has been configured with the Ubuntu Amazon Machine Image (AMI), EC2 instance type, Security Group, IAM Instance Profile and CloudOps ServiceDesk EC2 Key Pair required for launching identical web server instances.

**Screenshot**

![Launch Template Verification](../../screenshots/01-backend/72-launch-template-verification.png)

---

## 6.69 Auto Scaling Group Verification

**Purpose**

Demonstrates successful verification of the deployed Auto Scaling Group within the AWS Management Console. The screenshot confirms that the Auto Scaling Group is configured with the Launch Template, maintains a desired capacity of two instances, supports automatic scaling between two and four instances and is operating normally.

**Screenshot**

![Auto Scaling Group Verification](../../screenshots/01-backend/73-auto-scaling-group-verification.png)

---

## 6.70 Auto Scaling Instance Verification

**Purpose**

Demonstrates successful verification of the EC2 instances automatically launched by the Auto Scaling Group. The screenshot confirms that both instances are in the **InService** lifecycle state and have passed the configured health checks, validating successful integration between the Launch Template and Auto Scaling Group.

**Screenshot**

![Auto Scaling Instance Verification](../../screenshots/01-backend/74-auto-scaling-instance-verification.png)

---

## 6.71 Target Group Health Verification

**Purpose**

Demonstrates successful verification of the Application Load Balancer Target Group after integrating the Auto Scaling Group. The screenshot confirms that all registered EC2 instances are healthy and available to receive application traffic through the Application Load Balancer, validating successful end-to-end load balancing and automatic instance registration.

**Screenshot**

![Target Group Health Verification](../../screenshots/01-backend/75-target-group-health-verification.png)

---

## 6.72 Amazon S3 Terraform Plan

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the Amazon S3 storage infrastructure. The screenshot confirms that Terraform identified all S3 resources that would be provisioned, including the storage bucket, versioning, server-side encryption, lifecycle policy, public access protection and ownership controls before deployment.

**Screenshot**

![Amazon S3 Terraform Plan](../../screenshots/01-backend/76-amazon-s3-terraform-plan.png)

---

**Purpose**

Demonstrates successful execution of the Terraform planning phase before deploying the Amazon S3 storage infrastructure. The screenshot confirms that Terraform identified all S3 resources that would be provisioned, including the storage bucket, versioning, server-side encryption, lifecycle policy, public access protection and ownership controls before deployment.

**Screenshot**

![Amazon S3 Terraform Plan](../../screenshots/01-backend/76-amazon-s3-terraform-plan.png)

---

## 6.73 Amazon S3 Deployment

**Purpose**

Demonstrates successful deployment of the Amazon S3 storage infrastructure using Terraform. The screenshot confirms that Terraform successfully created the CloudOps ServiceDesk storage bucket together with its security configurations, encryption settings, versioning configuration and lifecycle policy.

**Screenshot**

![Amazon S3 Deployment](../../screenshots/01-backend/77-amazon-s3-deployment.png)

---

## 6.74 Amazon S3 Bucket Verification

**Purpose**

Demonstrates successful verification of the deployed Amazon S3 bucket within the AWS Management Console. The screenshot confirms that the CloudOps ServiceDesk storage bucket was created successfully and is available for securely storing application files and future project assets.

**Screenshot**

![Amazon S3 Bucket Verification](../../screenshots/01-backend/78-amazon-s3-bucket-verification.png)

---

## 6.75 Amazon S3 Versioning Verification

**Purpose**

Demonstrates successful verification that bucket versioning has been enabled. The screenshot confirms that Amazon S3 maintains multiple versions of stored objects, providing protection against accidental deletion, unintended modifications and supporting reliable data recovery.

**Screenshot**

![Amazon S3 Versioning Verification](../../screenshots/01-backend/79-amazon-s3-versioning-verification.png)

---

## 6.76 Amazon S3 Server-Side Encryption Verification

**Purpose**

Demonstrates successful verification of server-side encryption for the Amazon S3 bucket. The screenshot confirms that all newly uploaded objects are automatically encrypted using Amazon S3 managed keys (SSE-S3), ensuring that stored data remains protected while at rest.

**Screenshot**

![Amazon S3 Server-Side Encryption Verification](../../screenshots/01-backend/80-amazon-s3-encryption-verification.png)

---

## 6.77 Amazon RDS PostgreSQL Deployment

**Purpose**

Demonstrates successful deployment of the Amazon RDS PostgreSQL database using Terraform. The screenshot confirms that Terraform successfully provisioned the managed PostgreSQL database instance and completed the infrastructure deployment without errors.

**Screenshot**

![Amazon RDS PostgreSQL Deployment](../../screenshots/01-backend/81-amazon-rds-deployment.png)

---

## 6.78 Amazon RDS PostgreSQL Verification

**Purpose**

Demonstrates successful verification of the Amazon RDS PostgreSQL database within the AWS Management Console. The screenshot confirms that the database instance was provisioned successfully and is available for use within the CloudOps ServiceDesk infrastructure.

**Screenshot**

![Amazon RDS PostgreSQL Verification](../../screenshots/01-backend/82-amazon-rds-verification.png)

---

## 6.79 Amazon RDS Connectivity and Security Verification

**Purpose**

Demonstrates successful verification of the networking and security configuration for the Amazon RDS PostgreSQL database. The screenshot confirms that the database is deployed within the private subnets, associated with the correct Virtual Private Cloud (VPC), protected by a dedicated Security Group and configured as a non-publicly accessible database instance.

**Screenshot**

![Amazon RDS Connectivity and Security Verification](../../screenshots/01-backend/83-amazon-rds-connectivity.png)

---

## 6.80 Amazon RDS Configuration Verification

**Purpose**

Demonstrates successful verification of the Amazon RDS PostgreSQL configuration. The screenshot confirms the configured database engine, instance class, allocated storage, encryption settings and automated backup configuration for the managed database service.

**Screenshot**

![Amazon RDS Configuration Verification](../../screenshots/01-backend/84-amazon-rds-configuration.png)

---

## 6.81 Amazon RDS Terraform Outputs

**Purpose**

Demonstrates successful generation of Terraform outputs following the Amazon RDS deployment. The screenshot confirms that Terraform exported the database endpoint, identifier and port, providing the connection details required for future application integration.

**Screenshot**

![Amazon RDS Terraform Outputs](../../screenshots/01-backend/85-amazon-rds-terraform-outputs.png)

---

## 6.82 AWS Secrets Manager Deployment

**Purpose**

Demonstrates successful deployment of AWS Secrets Manager using Terraform. The screenshot confirms that the database secret and its initial secret version were successfully created and integrated into the CloudOps ServiceDesk infrastructure.

**Screenshot**

![AWS Secrets Manager Deployment](../../screenshots/01-backend/86-amazon-secrets-manager-deployment.png)

---

## 6.83 AWS Secrets Manager Verification

**Purpose**

Demonstrates successful verification of the AWS Secrets Manager secret within the AWS Management Console. The screenshot confirms the secret name, description, encryption key and resource identifier.

**Screenshot**

![AWS Secrets Manager Verification](../../screenshots/01-backend/87-amazon-secrets-manager-verification.png)

---

## 6.84 Secret Version Verification

**Purpose**

Demonstrates successful creation of the initial secret version. The screenshot confirms that the current version is securely stored and managed by AWS Secrets Manager.

**Screenshot**

![Secret Version Verification](../../screenshots/01-backend/88-amazon-secrets-manager-version.png)

---

## 6.85 Secret Value Verification

**Purpose**

Demonstrates successful storage of the PostgreSQL database username and password within AWS Secrets Manager. The screenshot confirms that sensitive credentials are securely managed and protected from direct exposure within the infrastructure code.

**Screenshot**

![Secret Value Verification](../../screenshots/01-backend/89-amazon-secrets-manager-secret-value.png)

---

## 6.86 Terraform Outputs Verification

**Purpose**

Demonstrates successful completion of the Terraform deployment after integrating AWS Secrets Manager. The screenshot confirms that the infrastructure remains operational and that Terraform successfully exported the required deployment outputs.

**Screenshot**

![Terraform Outputs Verification](../../screenshots/01-backend/90-amazon-secrets-manager-terraform-output.png)

---

## 6.91 AWS Systems Manager (SSM) Deployment

**Purpose**

Demonstrates the successful deployment of AWS Systems Manager (SSM) using Terraform. The screenshot confirms that the required IAM permissions have been successfully applied to enable secure Systems Manager integration.

**Screenshot**

![AWS Systems Manager Deployment](../../screenshots/01-backend/91-amazon-ssm-deployment.png)

---

## 6.92 EC2 IAM Role Verification

**Purpose**

Demonstrates successful verification of the EC2 IAM role configured for AWS Systems Manager. The screenshot confirms the IAM role, instance profile and associated identity required for secure instance management.

**Screenshot**

![EC2 IAM Role Verification](../../screenshots/01-backend/92-amazon-ssm-iam-role-verification.png)

---

## 6.93 AmazonSSMManagedInstanceCore Policy Verification

**Purpose**

Demonstrates that the AmazonSSMManagedInstanceCore AWS managed policy has been successfully attached to the EC2 IAM role, allowing Systems Manager to securely manage the CloudOps ServiceDesk EC2 instances.

**Screenshot**

![AmazonSSMManagedInstanceCore Policy Verification](../../screenshots/01-backend/93-amazon-ssm-policy-verification.png)

---

## 6.94 AWS Systems Manager Managed Nodes Verification

**Purpose**

Demonstrates successful registration of the CloudOps ServiceDesk EC2 instances with AWS Systems Manager. The screenshot confirms that the managed nodes are online and available for secure administration.

**Screenshot**

![AWS Systems Manager Managed Nodes Verification](../../screenshots/01-backend/94-amazon-ssm-managed-nodes.png)

---

## 6.95 AWS Systems Manager Session Manager Verification

**Purpose**

Demonstrates successful configuration of AWS Systems Manager Session Manager. The screenshot confirms that secure remote sessions can be established with the managed EC2 instances without requiring inbound SSH access.

**Screenshot**

![AWS Systems Manager Session Manager Verification](../../screenshots/01-backend/95-amazon-ssm-session-manager.png)

---

## 6.96 Amazon VPC Endpoint Deployment

**Purpose**

Demonstrates the successful deployment of an Amazon S3 Gateway VPC Endpoint using Terraform, enabling private connectivity between the CloudOps ServiceDesk VPC and Amazon S3 without traversing the public internet.

**AWS Console Navigation**

VPC → Endpoints

**What to expect**

- The CloudOps ServiceDesk S3 VPC Endpoint is created.
- The endpoint type is Gateway.
- The endpoint status is Available.
- The service name is com.amazonaws.eu-west-1.s3.

**Screenshot**

![Amazon VPC Endpoint Deployment](../../screenshots/01-backend/96-vpc-endpoint-deployment.png)

---

## 6.97 Amazon VPC Endpoint Verification

**Purpose**

Demonstrates verification that the Amazon S3 Gateway VPC Endpoint is correctly configured and associated with the CloudOps ServiceDesk VPC.

**AWS Console Navigation**

VPC → Endpoints → cloudops-servicedesk-s3-endpoint

**What to expect**

- The endpoint status is Available.
- The VPC is cloudops-servicedesk-vpc.
- The endpoint service is Amazon S3.
- The associated route table is displayed.

**Screenshot**

![Amazon VPC Endpoint Verification](../../screenshots/01-backend/97-amazon-vpc-endpoint-verification.png)

---

## 6.98 Amazon VPC Peering Deployment

**Purpose**

Demonstrates deployment of a VPC Peering Connection using Terraform to establish secure private communication between two Amazon VPCs.

**AWS Console Navigation**

VPC → Peering Connections

**What to expect**

- The VPC Peering Connection is created.
- The requester and accepter VPCs are displayed.
- The peering status is Active.

**Screenshot**

![Amazon VPC Peering Deployment](../../screenshots/01-backend/98-amazon-vpc-peering-deployment.png)

---

## 6.99 Amazon VPC Peering Verification

**Purpose**

Demonstrates successful verification of the VPC Peering Connection and confirms that both VPCs are securely connected.

**AWS Console Navigation**

VPC → Peering Connections → cloudops-servicedesk-vpc-peering

**What to expect**

- The peering connection status is Active.
- The requester and accepter VPC information is displayed.
- The requester and accepter CIDR blocks are shown.

**Screenshot**

![Amazon VPC Peering Verification](../../screenshots/01-backend/99-amazon-vpc-peering-verification.png)

---

## 6.100 Amazon VPC Peering Route Verification

**Purpose**

Demonstrates verification that the route tables have been updated to route traffic through the VPC Peering Connection.

**AWS Console Navigation**

VPC → Route Tables

**What to expect**

- A route exists for the remote VPC CIDR block.
- The target is the VPC Peering Connection.
- The route status is Active.

**Screenshot**

![Amazon VPC Peering Route Verification](../../screenshots/01-backend/100-amazon-vpc-peering-routing.png)

**---**

## 6.101 Amazon Route 53 Deployment

**Purpose**

Demonstrates the successful deployment of Amazon Route 53 DNS infrastructure using Terraform for the CloudOps ServiceDesk environment.

**Screenshot**

![Amazon Route 53 Deployment](../../screenshots/01-backend/101-amazon-route53-deployment.png)

**Navigation**

Terraform CLI

Run:

```bash
terraform apply
```

**Expected**

- Route 53 Hosted Zone is created successfully.
- Alias A record is created successfully.
- Terraform reports "Apply complete".
- No deployment errors are displayed.

**---**

## 6.102 Amazon Route 53 Hosted Zone Verification

**Purpose**

Demonstrates the successful creation of the Public Hosted Zone used to manage DNS records for the CloudOps ServiceDesk domain.

**Screenshot**

![Amazon Route 53 Hosted Zone Verification](../../screenshots/01-backend/102-amazon-route53-hosted-zone-verification.png)

**Navigation**

AWS Console

→ Route 53

→ Hosted zones

→ cloudopsservicedesk.com

**Expected**

- Public Hosted Zone is displayed.
- Domain name is cloudopsservicedesk.com.
- Hosted Zone is active.
- DNS records are available.

**---**

## 6.103 Amazon Route 53 Alias Record Verification

**Purpose**

Demonstrates the successful creation of the Alias A record that routes the CloudOps ServiceDesk domain to the Application Load Balancer.

**Screenshot**

![Amazon Route 53 Alias Record Verification](../../screenshots/01-backend/103-amazon-route53-alias-record-verification.png)

**Navigation**

AWS Console

→ Route 53

→ Hosted zones

→ cloudopsservicedesk.com

→ Select the **A** record

**Expected**

- Record Type is A.
- Alias is enabled.
- Target points to the CloudOps ServiceDesk Application Load Balancer.
- Routing Policy is Simple.

**---**

## 6.104 Amazon Route 53 Name Server Records Verification

**Purpose**

Demonstrates the automatically generated Name Server (NS) records responsible for delegating the CloudOps ServiceDesk domain to Amazon Route 53.

**Screenshot**

![Amazon Route 53 Name Server Records Verification](../../screenshots/01-backend/104-amazon-route53-name-server-records.png)

**Navigation**

AWS Console

→ Route 53

→ Hosted zones

→ cloudopsservicedesk.com

→ Select the **NS** record

**Expected**

- Record Type is NS.
- Four AWS Name Servers are listed.
- Routing Policy is Simple.
- TTL value is displayed.

**---**

## 6.105 Amazon Route 53 SOA Record Verification

**Purpose**

Demonstrates the automatically generated Start of Authority (SOA) record that defines the authoritative DNS configuration for the CloudOps ServiceDesk hosted zone.

**Screenshot**

![Amazon Route 53 SOA Record Verification](../../screenshots/01-backend/105-amazon-route53-soa-record-verification.png)

**Navigation**

AWS Console

→ Route 53

→ Hosted zones

→ cloudopsservicedesk.com

→ Select the **SOA** record

**Expected**

- Record Type is SOA.
- Primary Name Server is displayed.
- Administrative Contact is displayed.
- Serial Number is displayed.
- Refresh, Retry, Expire and TTL values are displayed.

 |## 6.106 Amazon ACM Terraform Deployment

**Purpose**

Demonstrates the deployment and integration of AWS Certificate Manager (ACM) with the CloudOps ServiceDesk infrastructure using Terraform, including DNS-based certificate validation through Amazon Route 53.

**Screenshot**

![Amazon ACM Terraform Deployment](../../screenshots/01-backend/106-amazon-acm-terraform-deployment.png)

**---**

## 6.107 Amazon ACM Certificate Validation

**Purpose**

Demonstrates successful SSL/TLS certificate issuance for cloudopsservicedesk.ie through AWS Certificate Manager (ACM), confirming successful DNS validation and integration with the Route 53 hosted zone.

**Screenshot**

![Amazon ACM Certificate Validation](../../screenshots/01-backend/107-amazon-acm-certificate-validation.png)

**---**

## 6.108 Amazon Route 53 Domain Access Verification

**Purpose**

Demonstrates successful public DNS resolution of cloudopsservicedesk.ie through Amazon Route 53, confirming that the registered domain routes successfully to the Terraform-provisioned CloudOps ServiceDesk application infrastructure.

**Screenshot**

![Amazon Route 53 Domain Access Verification](../../screenshots/01-backend/108-amazon-route53-domain-access-verification.png)

## 6.109 AWS Budget Terraform Apply

**Purpose**

Demonstrates successful Terraform deployment of an AWS monthly cost budget for the CloudOps ServiceDesk environment, establishing Infrastructure as Code (IaC) based cloud cost governance and expenditure monitoring.

**Screenshot**

![AWS Budget Terraform Apply](../../screenshots/01-backend/109-aws-budget-terraform-apply.png)

**---**

## 6.110 AWS Budget Terraform Deployment Verification

**Purpose**

Demonstrates successful verification of the Terraform-provisioned CloudOps ServiceDesk monthly AWS cost budget, confirming the $10 monthly budget limit, healthy status and configured cost alert thresholds.

**Screenshot**

![AWS Budget Terraform Deployment Verification](../../screenshots/01-backend/110-aws-budget-terraform-deployment-verification.png)

**---**

## 6.111 AWS Budget Notification Email Verification

**Purpose**

Demonstrates successful verification of the AWS Budget notification email recipient, confirming that automated budget and cost threshold notifications can be delivered for CloudOps ServiceDesk expenditure monitoring.

**Screenshot**

![AWS Budget Notification Email Verification](../../screenshots/01-backend/111-aws-budget-notification-email-verification.png)

**---**

## 6.112 AWS Cost Explorer Service Cost Analysis

**Purpose**

Demonstrates service-level AWS cost analysis using AWS Cost Explorer to identify cost activity across CloudOps ServiceDesk services, including Data Transfer, Secrets Manager, EC2, Elastic Load Balancing, Amazon RDS and Amazon S3.

**Screenshot**

![AWS Cost Explorer Service Cost Analysis](../../screenshots/01-backend/112-aws-cost-explorer-service-cost-analysis.png)

**---**

## 6.113 AWS RDS Manual Recovery Snapshot Verification

**Purpose**

Demonstrates verification of an encrypted Amazon RDS PostgreSQL manual recovery snapshot before database decommissioning, ensuring that a recoverable backup of the CloudOps ServiceDesk database was preserved.

**Screenshot**

![AWS RDS Manual Recovery Snapshot Verification](../../screenshots/01-backend/113-aws-rds-manual-recovery-snapshot-verification.png)

**---**

## 6.114 Terraform RDS Decommissioning Verification

**Purpose**

Demonstrates controlled decommissioning of the CloudOps ServiceDesk Amazon RDS PostgreSQL instance through Terraform after recovery protection was established, supporting infrastructure cost optimization while maintaining Infrastructure as Code control.

**Screenshot**

![Terraform RDS Decommissioning Verification](../../screenshots/01-backend/114-terraform-rds-decommissioning-verification.png)

**---**

## 6.115 AWS RDS Recovery Snapshot Copy Creation

**Purpose**

Demonstrates creation of an encrypted manual Amazon RDS recovery snapshot by copying the latest automated PostgreSQL backup before database decommissioning, preserving a recoverable database asset.

**Screenshot**

![AWS RDS Recovery Snapshot Copy Creation](../../screenshots/01-backend/115-aws-rds-recovery-snapshot-copy-creation.png)

**---**

## 6.116 AWS RDS Post-Decommission Recovery Snapshot Verification

**Purpose**

Demonstrates post-decommission verification that the encrypted 20 GB PostgreSQL manual recovery snapshot remained available after deletion of the Amazon RDS instance, confirming successful retention of the database recovery asset.

**Screenshot**

![AWS RDS Post-Decommission Recovery Snapshot Verification](../../screenshots/01-backend/116-aws-rds-post-decommission-recovery-snapshot-verification.png)

**---**

## 6.117 AWS Cost Explorer Post-Optimization Verification

**Purpose**

Demonstrates post-optimization AWS cost monitoring using AWS Cost Explorer, providing service-level verification of near-zero or zero current usage across key CloudOps ServiceDesk AWS services following decommissioning and cost-control activities.

**Screenshot**

![AWS Cost Explorer Post-Optimization Verification](../../screenshots/01-backend/117-aws-cost-explorer-post-optimization-verification.png)

**---**

## 6.118 Terraform Post-Optimization Infrastructure Verification

**Purpose**

Demonstrates final Terraform infrastructure verification after AWS cost optimization, resource decommissioning, route reconciliation and Terraform state cleanup, confirming that the deployed infrastructure matches the Infrastructure as Code configuration with no pending changes.

**Screenshot**

![Terraform Post-Optimization Infrastructure Verification](../../screenshots/01-backend/118-terraform-post-optimization-infrastructure-verification.png)

**---**

## 6.119 AWS Budget Forecasted Cost Alert Verification

**Purpose**

Demonstrates operational verification of the CloudOps ServiceDesk AWS monthly cost budget, showing that AWS Budgets automatically triggered an email notification when the forecasted monthly cost exceeded the configured 50% ($5.00) threshold of the $10.00 monthly budget.

**Screenshot**

![AWS Budget Forecasted Cost Alert Verification](../../screenshots/01-backend/119-aws-budget-forecasted-cost-alert-verification.png)

**---**

## 6.120 Terraform HTTPS Infrastructure Deployment Verification

**Purpose**

Demonstrates successful Terraform deployment of the CloudOps ServiceDesk HTTPS infrastructure, including the Application Load Balancer, target group, HTTP and HTTPS listeners, Route 53 application record and Auto Scaling Group integration.

**Screenshot**

![Terraform HTTPS Infrastructure Deployment Verification](../../screenshots/01-backend/120-terraform-https-infrastructure-deployment-verification.png)

**---**

## 6.121 AWS Application Load Balancer Target Group Health Verification

**Purpose**

Demonstrates successful health verification of the CloudOps ServiceDesk application target registered with the Application Load Balancer, confirming that the Auto Scaling EC2 instance is healthy and responding on HTTP port 80.

**Screenshot**

![AWS Application Load Balancer Target Group Health Verification](../../screenshots/01-backend/121-aws-alb-target-group-health-verification.png)

**---**

## 6.122 AWS HTTP-to-HTTPS Redirect Verification

**Purpose**

Demonstrates successful enforcement of secure application access through the AWS Application Load Balancer, confirming that HTTP requests on port 80 return an HTTP 301 permanent redirect to HTTPS on port 443.

**Screenshot**

![AWS HTTP-to-HTTPS Redirect Verification](../../screenshots/01-backend/122-aws-http-to-https-redirect-verification.png)

**---**

## 6.123 AWS HTTPS Application Access Verification

**Purpose**

Demonstrates successful secure access to the CloudOps ServiceDesk application over HTTPS, confirming an HTTP 200 OK response from the Apache web server through the Application Load Balancer.

**Screenshot**

![AWS HTTPS Application Access Verification](../../screenshots/01-backend/123-aws-https-application-access-verification.png)

**---**

## 6.124 AWS Application Load Balancer HTTPS Certificate Verification

**Purpose**

Demonstrates verification that the validated AWS Certificate Manager certificate is actively attached as the default TLS certificate to the CloudOps ServiceDesk Application Load Balancer HTTPS listener.

**Screenshot**

![AWS Application Load Balancer HTTPS Certificate Verification](../../screenshots/01-backend/124-aws-alb-https-certificate-verification.png)

## 6.125 Terraform Post-HTTPS FinOps Shutdown Verification

**Purpose**

Demonstrates controlled decommissioning of the temporary CloudOps ServiceDesk HTTPS testing infrastructure through Terraform after successful live verification, removing the Application Load Balancer and related resources while returning the Auto Scaling Group to its cost-optimized state.

**Screenshot**

![Terraform Post-HTTPS FinOps Shutdown Verification](../../screenshots/01-backend/125-terraform-post-https-finops-shutdown-verification.png)

**---**

## 6.126 Terraform Post-HTTPS FinOps State Verification

**Purpose**

Demonstrates final Terraform infrastructure consistency verification after HTTPS testing and FinOps shutdown, confirming that the deployed AWS infrastructure matches the Infrastructure as Code configuration with no pending changes.

**Screenshot**

![Terraform Post-HTTPS FinOps State Verification](../../screenshots/01-backend/126-terraform-post-https-finops-state-verification.png)


## 6.127 Ansible Localhost Connectivity Verification

**Purpose**

Demonstrates successful Ansible localhost connectivity verification, confirming that the configured inventory and managed Ubuntu environment are accessible for automated infrastructure configuration and management.

**Screenshot**

![Ansible Localhost Connectivity Verification](../../screenshots/01-backend/127-ansible-localhost-connectivity-verification.png)

---

## 6.128 Ansible System Verification Playbook Execution

**Purpose**

Demonstrates successful execution of the Ansible system verification playbook, confirming the Ubuntu 24.04 operating system, Python 3.12.3 environment and managed host connectivity without execution failures.

**Screenshot**

![Ansible System Verification Playbook Execution](../../screenshots/01-backend/128-ansible-system-verification-playbook-execution.png)

---

## 6.129 Ansible Apache Web Server Provisioning Verification

**Purpose**

Demonstrates automated Apache web server installation, configuration and service management using Ansible, confirming successful execution of the Apache provisioning playbook.

**Screenshot**

![Ansible Apache Web Server Provisioning Verification](../../screenshots/01-backend/129-ansible-apache-web-server-provisioning-verification.png)

---

## 6.130 Ansible Apache HTTP Response Verification

**Purpose**

Demonstrates successful Apache HTTP response verification, confirming that the provisioned web server is accessible and responding to requests through the local development environment.

**Screenshot**

![Ansible Apache HTTP Response Verification](../../screenshots/01-backend/130-ansible-apache-http-response-verification.png)

---

## 6.131 Ansible Apache Provisioning Idempotency Verification

**Purpose**

Demonstrates Ansible Apache provisioning idempotency verification, confirming that repeated playbook execution maintains the desired configuration without introducing unnecessary infrastructure changes.

**Screenshot**

![Ansible Apache Provisioning Idempotency Verification](../../screenshots/01-backend/131-ansible-apache-provisioning-idempotency-verification.png)

---

## 6.132 Ansible CloudOps Website Deployment Verification

**Purpose**

Demonstrates successful deployment of the CloudOps ServiceDesk website using Ansible and Apache, confirming automated website provisioning, deployment of web assets and successful access through the local web server.

**Screenshot**

![Ansible CloudOps Website Deployment Verification](../../screenshots/01-backend/132-ansible-cloudops-website-deployment-verification.png)

---

## 6.133 Pytest Health API Automated Unit Testing Verification

**Purpose**

Demonstrates successful automated Health API unit testing using Pytest, confirming application health response validation, UTC timestamp verification and mocked Celery background notification dispatch.

**Screenshot**

![Pytest Health API Automated Unit Testing Verification](../../screenshots/01-backend/133-pytest-health-api-unit-testing-verification.png)

---

## 6.134 GitHub Actions

**Purpose**

Demonstrates Continuous Integration (CI) workflow automation using GitHub Actions for infrastructure validation, application testing and deployment pipelines.

---

## 6.134 GitHub Actions CI Pipeline Execution Verification

**Purpose**

Demonstrates successful execution of the CloudOps ServiceDesk Continuous Integration pipeline using GitHub Actions after configuring an isolated testing environment, confirming successful dependency installation, dependency consistency validation, Python source code validation and automated application testing.

**Screenshot**

![GitHub Actions CI Pipeline Execution Verification](../../screenshots/01-backend/134-github-actions-ci-pipeline-execution-verification.png)

---

## 6.135 GitHub Actions Automated Application Testing Verification

**Purpose**

Demonstrates successful execution of automated Health API unit tests within the GitHub Actions environment using Pytest, confirming successful health check response validation, timestamp validation and background notification invocation verification, with all three tests passing and no test failures.

**Screenshot**

![GitHub Actions Automated Application Testing Verification](../../screenshots/01-backend/135-github-actions-automated-application-testing-verification.png)

---

## 6.136 Continuous Delivery (CD)

**Purpose**

Demonstrates automated application delivery using GitHub Actions, enabling consistent application packaging and controlled delivery following successful Continuous Integration validation.


---

## 6.136 Docker Application Image Build Verification

**Purpose**

Demonstrates the successful construction of the CloudOps ServiceDesk Docker application image, establishing a consistent containerized application environment in preparation for automated application delivery.

**Screenshot**

![Docker Application Image Build Verification](../../screenshots/01-backend/136-docker-application-image-build-verification.png)

---

## 6.137 Docker Image Sensitive File Exclusion Verification

**Purpose**

Demonstrates the successful exclusion of sensitive configuration files, environment variables, development resources and unnecessary project files from the Docker application image, reducing security exposure and preventing unintended disclosure of confidential information.

**Screenshot**

![Docker Image Sensitive File Exclusion Verification](../../screenshots/01-backend/137-docker-image-sensitive-file-exclusion-verification.png)

---

## 6.138 Docker Scout Initial Vulnerability Scan

**Purpose**

Demonstrates the initial container security assessment using Docker Scout, identifying vulnerabilities within application dependencies and operating system packages to establish a baseline for security remediation.

**Screenshot**

![Docker Scout Initial Vulnerability Scan](../../screenshots/01-backend/138-docker-scout-initial-vulnerability-scan.png)

---

## 6.139 PyJWT Authentication Security Tests Verification

**Purpose**

Demonstrates successful automated validation of the PyJWT authentication implementation, including token generation, payload validation, token expiration, malformed tokens, invalid signatures, missing claims and unauthorized signing algorithms.

**Screenshot**

![PyJWT Authentication Security Tests Verification](../../screenshots/01-backend/139-pyjwt-authentication-security-tests-verification.png)

---

## 6.140 Full Automated Regression Testing Verification

**Purpose**

Demonstrates successful execution of the complete automated regression testing suite following authentication security improvements, confirming that all twelve authentication and Health API tests passed successfully.

**Screenshot**

![Full Automated Regression Testing Verification](../../screenshots/01-backend/140-full-automated-regression-testing-verification.png)

---

## 6.141 Docker Image Rebuild After Authentication Remediation

**Purpose**

Demonstrates the successful reconstruction of the Docker application image following authentication dependency remediation, ensuring that the updated security implementation and application dependencies are incorporated into the containerized environment.

**Screenshot**

![Docker Image Rebuild After Authentication Remediation](../../screenshots/01-backend/141-docker-image-rebuild-after-authentication-remediation.png)

---

## 6.142 Docker Scout Post-Authentication Remediation Scan

**Purpose**

Demonstrates the reassessment of the Docker application image following authentication security remediation, validating the effectiveness of dependency updates and identifying remaining vulnerabilities requiring further investigation.

**Screenshot**

![Docker Scout Post-Authentication Remediation Scan](../../screenshots/01-backend/142-docker-scout-post-authentication-remediation-scan.png)

---

## 6.143 Docker Security-Hardened Image Build Verification

**Purpose**

Demonstrates the successful construction of the security-hardened Docker application image following operating system package updates, application dependency remediation and container security configuration improvements.

**Screenshot**

![Docker Security-Hardened Image Build Verification](../../screenshots/01-backend/143-docker-security-hardened-image-build-verification.png)

---

## 6.144 Docker Scout Security-Hardened Image Scan Verification

**Purpose**

Demonstrates successful vulnerability assessment of the security-hardened Docker application image using Docker Scout, evaluating the effectiveness of implemented security improvements and identifying residual container security risks.

**Screenshot**

![Docker Scout Security-Hardened Image Scan Verification](../../screenshots/01-backend/144-docker-scout-security-hardened-image-scan-verification.png)

---

## 6.145 Docker Runtime-Hardened Image Build Verification

**Purpose**

Demonstrates the successful construction of the runtime-hardened Docker application image, incorporating container security improvements and reducing unnecessary runtime components to minimize the application attack surface.

**Screenshot**

![Docker Runtime-Hardened Image Build Verification](../../screenshots/01-backend/145-docker-runtime-hardened-image-build-verification.png)

---

## 6.146 Docker Scout Runtime-Hardened Image Scan Verification

**Purpose**

Demonstrates the security assessment of the runtime-hardened Docker application image, validating the implemented container hardening measures and identifying remaining vulnerabilities within the application runtime environment.

**Screenshot**

![Docker Scout Runtime-Hardened Image Scan Verification](../../screenshots/01-backend/146-docker-scout-runtime-hardened-image-scan-verification.png)

---

## 6.147 Docker Scout No Fixable Vulnerabilities Verification

**Purpose**

Demonstrates the verification of vulnerabilities with available remediation using Docker Scout, confirming that no fixable vulnerabilities were reported within the scope of the configured vulnerability scan at the time of assessment.

Remaining vulnerabilities without available upstream security patches are acknowledged as residual security risks.

**Screenshot**

![Docker Scout No Fixable Vulnerabilities Verification](../../screenshots/01-backend/147-docker-scout-no-fixable-vulnerabilities-verification.png)

---

## 6.148 Post-Security Remediation Regression Testing Verification

**Purpose**

Demonstrates successful execution of automated regression testing following container security remediation, confirming that the implemented security improvements did not negatively affect the tested authentication and Health API functionality.

**Screenshot**

![Post-Security Remediation Regression Testing Verification](../../screenshots/01-backend/148-post-security-remediation-regression-testing-verification.png)

---

## 6.149 Isolated Docker Testing Image Build Verification

**Purpose**

Demonstrates the successful construction of a dedicated Docker testing image using a separate testing Dockerfile, providing an isolated Linux-based environment for automated application testing without introducing development and testing dependencies into the application delivery image.

**Screenshot**

![Isolated Docker Testing Image Build Verification](../../screenshots/01-backend/149-isolated-docker-testing-image-build-verification.png)

---

## 6.150 Linux Container Automated Regression Testing Verification

**Purpose**

Demonstrates successful execution of the complete automated regression testing suite within an isolated Linux Docker container using Python and Pytest.

All twelve authentication and Health API tests passed successfully, validating application compatibility within the containerized Linux environment.

**Screenshot**

![Linux Container Automated Regression Testing Verification](../../screenshots/01-backend/150-linux-container-automated-regression-testing-verification.png)

---

## 6.151 Hardened Application Container Startup Verification

**Purpose**

Demonstrates successful startup of the security-hardened CloudOps ServiceDesk application container, confirming that the application initializes correctly following container security remediation and runtime configuration improvements.

**Screenshot**

![Hardened Application Container Startup Verification](../../screenshots/01-backend/151-hardened-application-container-startup-verification.png)

---

## 6.152 Hardened Application Health API Verification

**Purpose**

Demonstrates successful execution of the Health API within the security-hardened application container, confirming application availability and successful HTTP response following container security improvements.

**Screenshot**

![Hardened Application Health API Verification](../../screenshots/01-backend/152-hardened-application-health-api-verification.png)

---

## 6.153 Hardened Application Database Connectivity Verification

**Purpose**

Demonstrates successful database connectivity between the security-hardened CloudOps ServiceDesk application container and the PostgreSQL database service, validating continued database accessibility following container security and runtime configuration improvements.

**Screenshot**

![Hardened Application Database Connectivity Verification](../../screenshots/01-backend/153-hardened-application-database-connectivity-verification.png)

---

## 6.154 Docker Compose Service Recovery Verification

**Purpose**

Demonstrates successful recovery of the Docker Compose application environment, confirming that the containerized services can be restored and initialized correctly following service interruption and configuration adjustments.

**Screenshot**

![Docker Compose Service Recovery Verification](../../screenshots/01-backend/154-docker-compose-service-recovery-verification.png)

---

## 6.155 Docker Database Schema Migration Verification

**Purpose**

Demonstrates successful execution of database schema migrations using Alembic within the containerized application environment, validating database schema consistency and compatibility between the application models and PostgreSQL database.

**Screenshot**

![Docker Database Schema Migration Verification](../../screenshots/01-backend/155-docker-database-schema-migration-verification.png)

---

## 6.156 Final Docker Delivery Image Build Verification

**Purpose**

Demonstrates the successful construction of the final security-hardened Docker application image following dependency remediation, operating system package updates, runtime hardening and application configuration improvements.

The image establishes the application packaging foundation required for the upcoming Continuous Delivery implementation.

**Screenshot**

![Final Docker Delivery Image Build Verification](../../screenshots/01-backend/156-final-docker-delivery-image-build-verification.png)

---

## 6.157 Final Docker Image Sensitive File Exclusion Verification

**Purpose**

Demonstrates the final verification of sensitive file exclusion from the Docker application delivery image, confirming that confidential configuration files, development resources and unnecessary project files are excluded from the packaged application environment.

**Screenshot**

![Final Docker Image Sensitive File Exclusion Verification](../../screenshots/01-backend/157-final-docker-image-sensitive-file-exclusion-verification.png)

---

## 6.158 Final Docker Delivery Image Vulnerability Scan

**Purpose**

Demonstrates the final vulnerability assessment of the security-hardened Docker application delivery image using Docker Scout, providing visibility into remaining security vulnerabilities following the implemented dependency remediation and container hardening measures.

**Screenshot**

![Final Docker Delivery Image Vulnerability Scan](../../screenshots/01-backend/158-final-docker-delivery-image-vulnerability-scan.png)

---

## 6.159 Final Docker Image No Fixable Vulnerabilities Verification

**Purpose**

Demonstrates the final verification of vulnerabilities with available security fixes within the Docker application delivery image.

The assessment confirms that no fixable vulnerabilities were reported within the scope of the configured scan at the time of verification. Remaining vulnerabilities without available upstream patches are recognized as residual security risks requiring future reassessment.

**Screenshot**

![Final Docker Image No Fixable Vulnerabilities Verification](../../screenshots/01-backend/159-final-docker-image-no-fixable-vulnerabilities-verification.png)

---

## 6.160 Final Isolated Application Runtime Verification

**Purpose**

Demonstrates successful execution of the final security-hardened Docker application image within an isolated containerized validation environment, confirming that the application remains operational independently of the local Python development environment.

**Screenshot**

![Final Isolated Application Runtime Verification](../../screenshots/01-backend/160-final-isolated-application-runtime-verification.png)

---

## 6.161 Hardened Application Authentication Integration Verification

**Purpose**

Demonstrates successful end-to-end authentication integration testing within the security-hardened Docker application environment.

The verification confirms successful user registration, user login, JWT access token generation, authenticated endpoint access and user identity validation.

The successful HTTP 403 Forbidden response also confirms that unauthorized access to administrator-protected resources is correctly restricted through Role-Based Access Control (RBAC).

**Screenshot**

![Hardened Application Authentication Integration Verification](../../screenshots/01-backend/161-hardened-application-authentication-integration-verification.png)

---

## 6.162 Continuous Delivery (CD)

**Purpose**

Demonstrates the successful implementation and execution of automated Continuous Delivery using GitHub Actions, enabling secure and consistent application packaging, container security validation and controlled application image publication following successful Continuous Integration validation.

I implemented secure Docker Hub authentication using a dedicated read-only access token stored within encrypted GitHub Actions repository secrets.

The pipeline automatically builds the CloudOps ServiceDesk Docker image, performs Trivy container vulnerability scanning, enforces the configured container security gate and publishes the validated application image to GitHub Container Registry (GHCR).

I also implemented image digest verification to establish container image integrity and traceability between the application source commit and the published container image.

**Validation Results**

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

**Container Registry**

`ghcr.io/jimokunbor/cloudops-servicedesk`

**Screenshot**

![Successful Continuous Delivery Pipeline](../../screenshots/01-backend/162-Successful-Continuous-Delivery-Pipeline.png)

*Figure 162: Successful automated Continuous Delivery pipeline demonstrating application validation, container vulnerability security gate enforcement, GHCR image publication, image integrity verification and source commit traceability.*

---

## 6.163 GitHub Actions CI/CD Pipeline Architecture and Workflow

**Purpose**

Demonstrates the architectural design and operational workflow of the implemented CloudOps ServiceDesk Continuous Integration and Continuous Delivery pipeline.

I developed this architecture diagram to illustrate how the application progresses from local development and source control through automated application validation, secure container image construction, vulnerability assessment, security gate enforcement and controlled container image publication.

The architecture establishes a structured and repeatable application delivery process while maintaining secure credential management, application quality assurance, container security and deployment readiness.

**Implemented Architecture Components**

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

**Security Architecture**

I implemented separate authentication mechanisms for Docker Hub base image retrieval and GitHub Container Registry image publication.

Docker Hub authentication uses a dedicated read-only access token stored within encrypted GitHub Actions repository secrets, while GitHub Container Registry authentication uses the automatically provided GitHub Actions token with restricted package publication permissions.

The pipeline enforces container vulnerability security requirements before application image publication. Passing the configured security gate does not necessarily indicate the complete absence of container vulnerabilities.

**Future Deployment Integration**

The architecture establishes the foundation for future Kubernetes orchestration, AWS production infrastructure integration, centralized monitoring, logging and production application deployment.

These deployment components remain planned milestones and are not classified as completed implementations within the current CI/CD development phase.

**Screenshot**

![GitHub Actions CI/CD Pipeline Architecture](../../screenshots/01-backend/163-GitHub-Actions-CICD-Pipeline-Architecture.png)

*Figure 163: CloudOps ServiceDesk GitHub Actions CI/CD pipeline architecture illustrating source control integration, automated application validation, secure container construction, vulnerability scanning, security gate enforcement, container image publication and future deployment integration.*

---

## 6.164 Kubernetes

**Purpose**

Demonstrates container orchestration and application deployment using Kubernetes, providing automated scaling, self-healing and high availability for the CloudOps ServiceDesk platform.

**Screenshot**

*To be added after implementation.*

---

## 6.165 AWS Production Infrastructure

**Purpose**

Demonstrates the complete production deployment of the CloudOps ServiceDesk infrastructure within Amazon Web Services, including networking, compute, storage, security, monitoring and application services.

**Screenshot**

*To be added after implementation.*

---

## 6.166 Prometheus

**Purpose**

Demonstrates infrastructure and application metrics collection using Prometheus for performance monitoring and operational visibility.

**Screenshot**

*To be added after implementation.*

---

## 6.167 Grafana

**Purpose**

Demonstrates infrastructure and application dashboard visualization using Grafana, providing real-time monitoring, performance analysis and operational reporting.

**Screenshot**

*To be added after implementation.*

---

## 6.168 Loki

**Purpose**

Demonstrates centralized log aggregation, storage and visualization using Loki for infrastructure and application log analysis.

**Screenshot**

*To be added after implementation.*

---

## 6.169 Production Deployment

**Purpose**

Demonstrates the completed production deployment of the CloudOps ServiceDesk platform, validating the successful integration of all infrastructure, application and DevOps components within the enterprise cloud environment.

**Screenshot**

*To be added after implementation.*

---

# 9. Revision History

| Version | Description |
|----------|-------------|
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