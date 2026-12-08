# Spring Enterprise and Cloud Academy

A no-dependency command-line and browser academy for Spring, Spring Boot,
Spring AI, Spring Cloud, AWS, Azure and the Java cloud SDKs.

## Tracks

- Why Spring and Framework Internals
- Design Patterns in Spring
- Spring Core and Configuration
- Spring Boot
- Spring Web and Reactive APIs
- Spring Data and Persistence
- Spring Security
- Spring Cloud and Microservices
- Spring AI
- Spring on AWS
- Spring on Azure
- AWS Java SDK v2
- Azure Java SDK
- Real-Time Integration Labs
- Interview Preparation

Every topic includes:

- what the concept is;
- why it exists;
- how Java/Spring uses it;
- production caution;
- Spring/SDK internals;
- business/system diagram;
- Java/Spring example;
- configuration/cloud setup;
- interview angle;
- official reference.

## What is covered

### Spring foundations and internals

- Java/Jakarta EE history and Spring's value
- IoC, Dependency Injection and ApplicationContext
- bean definition, creation, lifecycle and destruction
- constructor injection, scopes and circular dependency behavior
- CGLIB/JDK proxies, AOP and self-invocation
- auto-configuration and SpringApplication startup
- configuration conditions, profiles and typed properties

### Patterns

- Factory Method, BeanFactory and `@Bean`
- Singleton and Prototype
- Proxy
- Strategy
- Template Method
- Observer/application events
- Front Controller/MVC
- Repository and adapter patterns

### Spring ecosystem

- MVC, REST, WebFlux, validation and OpenAPI
- JPA, JDBC, R2DBC, repositories, migration and cache
- SecurityFilterChain, OAuth2/OIDC/JWT, method security
- Gateway, Config, resilience, tracing and Kubernetes
- Actuator, testing slices, embedded server and packaging

### Spring AI

- ChatClient and ChatModel
- prompt templates and structured output
- embedding/vector-store integration
- RAG advisors
- tool/function calls
- evaluation, model comparison and observability

### AWS integration

- Spring Cloud AWS
- S3
- SQS/SNS
- RDS/DynamoDB
- Secrets Manager/Parameter Store
- ECS/EKS/Lambda
- IAM/default credential chain
- LocalStack/Testcontainers

### AWS Java SDK v2

- service client architecture
- credentials and caller identity
- pagination
- async `CompletableFuture`
- S3
- SQS/SNS
- DynamoDB Enhanced Client
- Secrets Manager, SSM, KMS, STS
- retries, timeouts, endpoint override and testing

### Azure integration

- DefaultAzureCredential/Managed Identity
- Service Bus/Event Hubs
- Blob/Queue/Data Lake
- Cosmos DB and Azure SQL
- Key Vault
- App Service, Container Apps and AKS
- Application Insights

### Azure Java SDK

- builder/pipeline architecture
- credential and token scope
- Blob/queue
- Service Bus processor
- Event Hubs partitions/checkpoints
- Key Vault
- Cosmos DB
- Azure Resource Manager
- paging, polling, retry and emulator testing

## Terminal academy

PowerShell:

```powershell
python C:\Agents\Spring\runManually.py
```

Git Bash:

```bash
cd /c/Agents/Spring
./runManually.py
```

Ubuntu/WSL:

```bash
cd /mnt/c/Agents/Spring
./runManually.py
./runManuallyUi.sh
# Permission-safe fallback:
bash ./runManuallyUi.sh
```

Direct examples:

```powershell
python C:\Agents\Spring\runManually.py --list --track why
python C:\Agents\Spring\runManually.py --track boot --list
python C:\Agents\Spring\runManually.py --track aws-sdk --list
python C:\Agents\Spring\runManually.py --track azure-sdk --list
python C:\Agents\Spring\runManually.py --track ai --list
python C:\Agents\Spring\runManually.py --progress
```

## Browser academy

```powershell
python C:\Agents\Spring\runManuallyUi.py
python C:\Agents\Spring\runManuallyUi.py --browser chrome
python C:\Agents\Spring\runManuallyUi.py --browser firefox
```

Git Bash:

```bash
cd /c/Agents/Spring
./runManuallyUi.sh --browser chrome
```

Browser features:

- track/group/search
- compact WHAT / WHY / HOW / AVOID quick view
- generated SVG architecture diagram
- Java/Spring code
- configuration and cloud setup
- copy code/config/diagram
- Previous/Next
- progress and confidence self-review
- empty-filter state and official source

## Tests

```powershell
python -m unittest discover -s C:\Agents\Spring\tests -v
```

No third-party Python package is required. Java snippets illustrate application
integration; provider credentials, dependency versions and cloud infrastructure
must be configured only in an authorized target environment.

## Latest Updates capability

Choose **Latest Updates** in the terminal or browser, or run `python runManually.py --latest`. The no-dependency checker visits a small bounded set of official HTTPS project/documentation pages, records checked-at UTC time and fingerprints in ignored `.data/latest-updates.json`, and labels each source **ONLINE** or **FALLBACK**. Each result explains why it matters and what to learn next; `--latest-cache` is explicitly offline.

Official URLs checked:

- https://spring.io/projects/spring-boot
- https://docs.spring.io/spring-framework/reference/
- https://spring.io/projects/spring-security
- https://spring.io/projects/spring-data
- https://spring.io/projects/spring-cloud
- https://docs.spring.io/spring-ai/reference/

Content fingerprints detect only that an official page changed. They are not a release parser, compatibility matrix or feature summary. When network/TLS is unavailable, cached or bundled metadata remains visible without claiming that it is current. Use the linked official migration, support and compatibility pages before changing dependencies.
