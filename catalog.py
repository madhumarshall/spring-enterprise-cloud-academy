from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable


@dataclass(frozen=True)
class Topic:
    id: str
    track: str
    group: str
    title: str
    level: str
    concept: str
    why: str
    usage: str
    caution: str
    java_code: str
    configuration: str
    internals: str
    interview: str
    nodes: tuple[str, ...]
    edges: tuple[tuple[str, str, str], ...]
    source: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "track": self.track,
            "group": self.group,
            "title": self.title,
            "level": self.level,
            "concept": self.concept,
            "why": self.why,
            "usage": self.usage,
            "caution": self.caution,
            "javaCode": self.java_code,
            "configuration": self.configuration,
            "internals": self.internals,
            "interview": self.interview,
            "diagram": {
                "nodes": list(self.nodes),
                "edges": [
                    {"from": source, "to": target, "label": label}
                    for source, target, label in self.edges
                ],
            },
            "source": self.source,
        }


TRACKS: dict[str, dict[str, str]] = {
    "why": {
        "title": "Why Spring and Framework Internals",
        "summary": "Java/Jakarta EE history, DI/IoC, container internals, bean lifecycle, proxies, annotations and Spring architecture.",
        "source": "https://docs.spring.io/spring-framework/reference/",
    },
    "patterns": {
        "title": "Design Patterns in Spring",
        "summary": "Factory, proxy, template, strategy, observer, front controller, repository, adapter, singleton and decorator patterns.",
        "source": "https://spring.io/projects/spring-framework",
    },
    "core": {
        "title": "Spring Core and Configuration",
        "summary": "Beans, configuration, scopes, profiles, validation, resources, events, AOP and lifecycle extension points.",
        "source": "https://docs.spring.io/spring-framework/reference/core.html",
    },
    "boot": {
        "title": "Spring Boot",
        "summary": "Auto-configuration, starters, embedded server, Actuator, profiles, testing, packaging and operations.",
        "source": "https://docs.spring.io/spring-boot/reference/",
    },
    "web": {
        "title": "Spring Web and APIs",
        "summary": "MVC, REST, WebFlux, serialization, validation, filters, interceptors, OpenAPI and error handling.",
        "source": "https://docs.spring.io/spring-framework/reference/web.html",
    },
    "data": {
        "title": "Spring Data and Persistence",
        "summary": "JPA, JDBC, R2DBC, transactions, repositories, migrations, caching, MongoDB and Redis.",
        "source": "https://spring.io/projects/spring-data",
    },
    "security": {
        "title": "Spring Security",
        "summary": "Authentication, authorization, OAuth2/OIDC, JWT, sessions, method security and cloud identity.",
        "source": "https://docs.spring.io/spring-security/reference/",
    },
    "cloud": {
        "title": "Spring Cloud and Microservices",
        "summary": "Gateway, Config, discovery, OpenFeign, resilience, tracing, messaging and Kubernetes deployment.",
        "source": "https://spring.io/projects/spring-cloud",
    },
    "ai": {
        "title": "Spring AI",
        "summary": "Model clients, prompts, embeddings, vector stores, RAG, tools, advisors, evaluation, observability and safety.",
        "source": "https://docs.spring.io/spring-ai/reference/",
    },
    "aws": {
        "title": "Spring on AWS",
        "summary": "Spring Cloud AWS, S3, SQS, SNS, Secrets Manager, RDS, DynamoDB, ECS, EKS, Lambda and managed identity.",
        "source": "https://docs.awspring.io/",
    },
    "azure": {
        "title": "Spring on Azure",
        "summary": "App Service, Container Apps, AKS, Service Bus, Event Hubs, Cosmos DB, Storage, Key Vault and Managed Identity.",
        "source": "https://learn.microsoft.com/azure/developer/java/spring-framework/",
    },
    "aws-sdk": {
        "title": "AWS Java SDK v2",
        "summary": "SDK architecture, credentials, clients, pagination, waiters, async, S3, SQS, DynamoDB, Secrets, KMS, CloudWatch and testing.",
        "source": "https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/home.html",
    },
    "azure-sdk": {
        "title": "Azure Java SDK",
        "summary": "DefaultAzureCredential, Storage, Service Bus, Event Hubs, Key Vault, Cosmos DB, Monitor, ARM, paging, retry and testing.",
        "source": "https://learn.microsoft.com/java/api/overview/azure/",
    },
    "labs": {
        "title": "Spring and Cloud Integration Labs",
        "summary": "End-to-end Java/Spring labs from local service to Docker, Kubernetes, AWS and Azure.",
        "source": "https://spring.io/guides",
    },
    "interview": {
        "title": "Spring, Cloud and SDK Interview Preparation",
        "summary": "Questions and answer patterns for internals, Boot, data, security, microservices, Spring AI and cloud SDKs.",
        "source": "https://docs.spring.io/",
    },
}

TOPICS: list[Topic] = []


def add(
    track: str,
    group: str,
    title: str,
    concept: str,
    *content: object,
    level: str = "core",
    source: str | None = None,
) -> None:
    values = list(content)
    if (
        len(values) >= 2
        and isinstance(values[-2], (tuple, list))
        and all(isinstance(item, str) for item in values[-2])
        and isinstance(values[-1], (tuple, list))
        and all(
            isinstance(item, (tuple, list)) and len(item) == 3
            for item in values[-1]
        )
    ):
        nodes, edges = values[-2], values[-1]
        values = values[:-2]
    else:
        nodes = ("Java Application", "Spring Framework", "Cloud or Infrastructure")
        edges = (
            ("Java Application", "Spring Framework", "managed behavior"),
            ("Spring Framework", "Cloud or Infrastructure", "integration call"),
        )
    if len(values) == 8:
        why, usage, caution, java_code, configuration, internals, interview, extra = values
        if not isinstance(extra, str):
            raise TypeError(f"{track}:{title} expected the eighth argument to be a string")
        interview = str(interview) + "\n" + str(extra)
    elif len(values) == 7:
        why, usage, caution, java_code, configuration, internals, interview = values
    elif len(values) == 6:
        guidance, caution, java_code, configuration, internals, interview = values
        why = usage = guidance
    elif len(values) == 5:
        guidance, caution, java_code, internals, interview = values
        why = usage = guidance
        configuration = "Configuration is shown in the Java/cloud example and deployment steps."
    else:
        raise TypeError(
            f"{track}:{title} expected 6-8 semantic/code values, got {len(values)}"
        )
    if not all(
        isinstance(value, str)
        for value in (why, usage, caution, java_code, configuration, internals, interview)
    ):
        raise TypeError(f"{track}:{title} fields must be strings")
    stem = "".join(character.lower() if character.isalnum() else "-" for character in title)
    identifier = "-".join(part for part in stem.split("-") if part)[:84]
    TOPICS.append(
        Topic(
            f"{track}-{identifier}",
            track,
            group,
            title,
            level,
            concept,
            why,
            usage,
            caution,
            java_code.strip() + "\n",
            configuration.strip() + "\n",
            internals,
            interview,
            tuple(nodes),
            tuple(edges),
            source or TRACKS[track]["source"],
        )
    )


add(
    "why", "Enterprise Java", "Why Spring exists",
    "Spring provides a consistent programming model for enterprise Java through dependency injection, AOP, transaction abstraction, templates and integration modules.",
    "It reduces framework coupling and repetitive infrastructure code while preserving plain Java objects and clear testability.",
    "Build business components as regular Java classes, declare dependencies and let the container wire, proxy and manage them.",
    "A container is not a substitute for domain design; excessive annotations and hidden proxy behavior can obscure control flow.",
    """@Service
public class OrderService {
    private final OrderRepository repository;
    public OrderService(OrderRepository repository) { this.repository = repository; }
}""",
    """application: layered enterprise Java
approach: POJO + dependency injection + modular infrastructure""",
    "ApplicationContext creates/configures/proxies beans before requests arrive; dependencies point to managed objects rather than direct construction.",
    "Interview answer: Spring exists to simplify enterprise Java by applying IoC and reusable infrastructure without requiring business classes to inherit framework classes.",
    ("Business Service", "ApplicationContext", "Repository", "Database"),
    (("ApplicationContext", "Business Service", "inject"), ("ApplicationContext", "Repository", "create bean"), ("Business Service", "Repository", "use"), ("Repository", "Database", "persist")),
    level="fundamentals",
)
add(
    "why", "Java EE Evolution", "Spring versus Jakarta EE / J2EE",
    "Jakarta EE defines container specifications while Spring Framework and Spring Boot provide opinionated libraries/integration over standard Java and optional Jakarta APIs.",
    "Spring allows incremental adoption outside a full application server and integrates Jakarta standards such as JPA, Servlet, Validation and JMS.",
    "Use Jakarta APIs where portability is important and Spring abstractions where infrastructure composition/productivity is improved.",
    "Do not assume every Spring API is a Jakarta standard or that Spring Boot requires a traditional Java EE application server.",
    """@RestController
class HealthController {
    @GetMapping("/health")
    String health() { return "ok"; }
}""",
    """runtime: embedded server or external container
standards: Servlet/JPA/Jakarta Validation/JMS
Spring adds composition and defaults""",
    "DispatcherServlet, Spring MVC, validators and data modules adapt Jakarta interfaces and application beans into the Spring programming model.",
    "Interview answer: Spring complements Jakarta standards and can run in lightweight embedded deployments, while Jakarta EE focuses on standardized APIs and containers.",
    ("Java App", "Spring Framework", "Jakarta APIs", "Embedded Server"),
    (("Java App", "Spring Framework", "programming model"), ("Spring Framework", "Jakarta APIs", "implements/uses"), ("Spring Framework", "Embedded Server", "configures")),
)
add(
    "why", "IoC Container", "ApplicationContext and bean creation",
    "ApplicationContext is the central IoC container that holds bean definitions, creates objects, injects dependencies and applies lifecycle/configuration processors.",
    "The container controls construction and cross-cutting behavior so application code depends on interfaces and small contracts.",
    "Define beans by constructor injection and use configuration modules to make object graphs explicit and testable.",
    "Component scanning too broadly or circular dependencies can make startup behavior difficult to understand.",
    """AnnotationConfigApplicationContext context =
    new AnnotationConfigApplicationContext(AppConfig.class);
OrderService service = context.getBean(OrderService.class);""",
    """context phase 1: load definitions
phase 2: process definitions
phase 3: instantiate and wire
phase 4: initialize/proxy
phase 5: publish ready events""",
    "BeanDefinitionRegistry, ConfigurationClassPostProcessor, BeanPostProcessors and BeanFactory participate in converting definitions into ready objects.",
    "Interview answer: ApplicationContext extends BeanFactory with events, resource access, AOP support and bean post-processing.",
    ("Configuration", "ApplicationContext", "BeanFactory", "BeanPostProcessors", "Ready Bean"),
    (("Configuration", "ApplicationContext", "register"), ("ApplicationContext", "BeanFactory", "create"), ("BeanFactory", "BeanPostProcessors", "wrap/init"), ("BeanPostProcessors", "Ready Bean", "publish")),
)
add(
    "why", "IoC Container", "Dependency injection and constructor injection",
    "Dependency injection supplies collaborators from outside a class rather than allowing the class to create them.",
    "Constructor injection makes required dependencies explicit, immutable and easy to instantiate in a test.",
    "Use constructor injection for required state and setter/optional injection only for genuinely optional collaborators.",
    "Field injection is harder to see/test and can hide missing dependencies or large object responsibilities.",
    """@Service
public class PaymentService {
    private final Gateway gateway;
    private final Audit audit;
    public PaymentService(Gateway gateway, Audit audit) {
        this.gateway = gateway; this.audit = audit;
    }
}""",
    """prefer: final fields + constructor
avoid: static application-context lookup in business code""",
    "The autowire candidate resolver selects a matching bean definition, checks qualifiers/primary markers and invokes the constructor during bean wiring.",
    "Interview answer: constructor injection expresses required invariants and supports straightforward unit tests without a Spring context.",
)
add(
    "why", "Bean Lifecycle", "Spring bean lifecycle",
    "A Spring bean progresses from instantiation through population, aware callbacks, post-processors, initialization, use and destruction.",
    "Use standard initialization/destroy callbacks for real lifecycle resources and prefer managed abstractions over manual startup threads.",
    "An early reference or unsafe singleton initialization can escape partially initialized state.",
    """@Component
class Worker {
    @PostConstruct void start() { }
    @PreDestroy void stop() { }
}""",
    """instantiate -> inject -> BeanPostProcessor before -> init -> ready -> destroy""",
    "InstantiationAwareBeanPostProcessor, initialization callbacks and destruction callbacks run around the managed bean lifecycle.",
    "Interview answer: lifecycle gives extension points but should not duplicate the normal constructor and dependency wiring responsibilities.",
)
add(
    "why", "AOP and Proxies", "Spring AOP and proxy-based interception",
    "Spring AOP applies cross-cutting advice such as transactions, security and metrics to method invocation boundaries.",
    "Use AOP for infrastructure behavior that consistently wraps stable method boundaries.",
    "Self-invocation bypasses a proxy, and too many aspects can hide performance/control flow.",
    """@Transactional
public void place(Order order) {
    repository.save(order);
}""",
    """proxy type: JDK dynamic proxy or CGLIB
interceptor chain wraps bean method call""",
    "Spring generally creates a proxy around a bean; calls through the proxy enter advice/interceptors before reaching the target bean.",
    "Interview answer: AOP moves cross-cutting infrastructure outside business code using proxy or weaving boundaries.",
    ("Caller", "Spring Proxy", "Advice", "Target Bean", "Database"),
    (("Caller", "Spring Proxy", "call"), ("Spring Proxy", "Advice", "before"), ("Advice", "Target Bean", "invoke"), ("Target Bean", "Database", "work"), ("Target Bean", "Advice", "after")),
    level="advanced",
)
add(
    "why", "Boot Internals", "Spring Boot application startup",
    "Spring Boot builds an application environment, reads configuration, registers auto-configuration and starts the embedded server plus managed components.",
    "Use Boot for convention-based service startup while retaining explicit conditions and override points.",
    "Do not debug startup as if all dependencies are magic; inspect auto-configuration conditions and bean definitions.",
    """@SpringBootApplication
public class App {
  public static void main(String[] args) {
    SpringApplication.run(App.class, args);
  }
}""",
    """bootstrap:
environment -> context -> auto-config -> beans -> ready -> events""",
    "SpringApplication prepares the environment, creates ApplicationContext, registers config classes, refreshes beans and publishes startup events.",
    "Interview answer: Boot is a convention layer over Spring that composes configuration and starters, not a different IoC model.",
)


add(
    "patterns", "Creational Patterns", "Factory Method and BeanFactory",
    "Bean creation is driven by definitions and factory methods rather than direct caller construction.",
    "Use factories/FactoryBeans to create infrastructure clients with setup, aliases and lifecycle.",
    "A factory that hides nondeterministic configuration or heavy side effects is harder to test and diagnose.",
    """@Bean
DataSource dataSource(Environment env) {
    return DataSourceBuilder.create()
      .url(env.getRequiredProperty("db.url")).build();
}""",
    """factory method returns fully configured object
Spring owns lifecycle of returned bean""",
    "Factory methods become bean definitions; BeanFactory invokes the method and manages the returned object.",
    "Interview answer: Spring's @Bean methods are factory methods registered with the IoC container.",
)
add(
    "patterns", "Creational Patterns", "Singleton and prototype scopes",
    "Singleton is the default per-Spring-container bean instance; prototype creates a new instance for each retrieval.",
    "Use singleton for stateless/thread-safe services and prototype only for stateful objects with explicit lifecycle.",
    "A mutable singleton is shared across threads and requests and can cause leakage or races.",
    """@Component
@Scope("prototype")
class BatchJobContext { }""",
    """singleton: one per ApplicationContext
prototype: container creates but does not manage full destruction""",
    "Scope resolvers and bean factory create/cached objects according to scope; prototype destruction is generally caller responsibility.",
    "Interview answer: Spring singleton is container scope, not JVM-wide singleton semantics.",
)
add(
    "patterns", "Structural Patterns", "Proxy for @Transactional and security",
    "Spring proxies add interception for transaction, security, cache and other cross-cutting behaviors.",
    "Place annotations on externally invoked bean methods and use proxy-aware self-invocation/refactoring where required.",
    "Self-invocation and final/private methods can bypass proxy advice depending on proxy type.",
    """@Transactional
@PreAuthorize("hasRole('ADMIN')")
public void approve(Order order) { }""",
    """JDK proxy -> interface
CGLIB proxy -> class
advice chain -> target method""",
    "ProxyFactory and auto-proxy creators wrap target beans with ordered interceptors.",
    "Interview answer: Spring uses proxy interception to keep business code separate from transaction/security mechanics.",
)
add(
    "patterns", "Behavioral Patterns", "Strategy with ordered bean collections",
    "Spring can inject all implementations of an interface as a map/list and select one by context or key.",
    "Use strategies for payment/provider algorithms, serializers and extensible policies.",
    "Dynamic plugin selection still needs explicit registration and validation rather than accidental bean order.",
    """public OrderProcessor(Map<String, OrderStrategy> strategies) {
    this.strategies = strategies;
}
strategies.get(channel).process(order);""",
    """multiple beans implement one interface
qualifier/order/bean name selects strategy""",
    "Dependency resolution collects compatible beans; ordered lists and named maps preserve selection semantics.",
    "Interview answer: multiple Spring beans behind an interface make Strategy explicit and extensible.",
)
add(
    "patterns", "Behavioral Patterns", "Template Method in RestTemplate/JdbcTemplate",
    "Templates encapsulate repeatable low-level lifecycle and expose extension points/callbacks.",
    "Use a template instead of duplicating connection, execution, result mapping and cleanup.",
    "Template convenience does not remove timeout, transaction, error or security responsibilities.",
    """jdbcTemplate.query(
    "select id, name from customer where id=?",
    (rs, row) -> new Customer(rs.getString(1), rs.getString(2)),
    customerId);""",
    """template owns resource lifecycle
callback maps application-specific result""",
    "Template classes control acquisition/cleanup while callbacks supply variable behavior.",
    "Interview answer: Spring templates implement Template Method around resource/API ceremony.",
)
add(
    "patterns", "Behavioral Patterns", "Observer through Spring events",
    "Spring events decouple publishers from in-process observers/listeners.",
    "Use for local cross-cutting reactions, with clear synchronous/async and transaction-phase behavior.",
    "Application events are in-process and not a substitute for a durable external message broker.",
    """publisher.publishEvent(new OrderCreated(order.id()));
@EventListener
void audit(OrderCreated event) { }""",
    """synchronous by default
@Async or transactional event listener changes delivery semantics""",
    "ApplicationEventMulticaster matches listeners and invokes them according to execution/transaction configuration.",
    "Interview answer: Observer is useful for local event notification, but not durable distributed messaging.",
)
add(
    "patterns", "Web and Data Patterns", "Front Controller, MVC, Repository and adapter",
    "DispatcherServlet is a Front Controller; controllers/handlers separate request processing and repositories adapt domain code to persistence.",
    "Keep request translation in controllers, orchestration in services and data access behind repository contracts.",
    "Business logic in controllers or repositories makes layers difficult to test and reuse.",
    """@RestController
class OrderController {
    private final OrderService service;
    @PostMapping("/orders")
    Order create(@Valid @RequestBody CreateOrder input) { return service.create(input); }
}""",
    """DispatcherServlet -> HandlerMapping -> Controller -> Service -> Repository""",
    "Spring MVC handler mappings/adapters, argument resolvers and repositories compose established front-controller/MVC/data-access patterns.",
    "Interview answer: Spring wires framework patterns together but the application still owns clear boundary responsibilities.",
    level="advanced",
)


add(
    "core", "Configuration", "@Configuration, @Bean and @Component",
    "@Configuration classes use CGLIB enhancement to preserve singleton @Bean method semantics; @Component is discovered and instantiated as a bean definition.",
    "Use configuration classes to build infrastructure clients and component annotations for application-owned services.",
    "Calling bean methods from plain unmanaged contexts or mixing too many configuration concerns bypasses the intended model.",
    """@Configuration
class ClientConfig {
    @Bean
    RestClient restClient(RestClient.Builder builder) {
        return builder.baseUrl("https://api.example").build();
    }
}""",
    """configuration class: processed
bean definition: registered
component scan: optional discovery""",
    "ConfigurationClassPostProcessor processes @Bean declarations and component scans; bean method calls inside a configuration are intercepted for singleton retrieval.",
    "Interview answer: @Bean is explicit factory configuration; @Component enables classpath discovery.",
)
add(
    "core", "Configuration", "Profiles and conditional configuration",
    "Profiles and conditions activate bean definitions based on environment, classpath and properties.",
    "Use conditions for optional infrastructure variants and test/prod integrations; keep runtime properties external.",
    "A profile explosion can create undocumented combinations and startup-only surprises.",
    """@Configuration
@Profile("cloud")
class CloudMetricsConfig { }""",
    """spring.profiles.active: dev
@ConditionalOnProperty / @Profile evaluate before bean creation""",
    "Condition evaluators examine metadata/environment before bean registration; this is central to auto-configuration.",
    "Interview answer: profiles select broad environments; conditions select narrow capability presence/configuration.",
)
add(
    "core", "Configuration", "@ConfigurationProperties and validation",
    "Typed configuration properties bind external values into Java objects with validation and conversion.",
    "Use immutable record/class configuration and fail fast for invalid required settings.",
    "Loose property names, secrets in committed YAML and missing validation create deployment drift.",
    """@Validated
@ConfigurationProperties("orders")
public record OrderProperties(
    @NotNull Duration timeout,
    @Min(1) int maxRetries
) {}""",
    """orders.timeout: 5s
orders.max-retries: 3""",
    "ConfigurationPropertiesBinder converts the Environment to typed objects and validation occurs on binding.",
    "Interview answer: typed validated properties create an explicit configuration contract at startup.",
)
add(
    "core", "AOP and Events", "BeanPostProcessor and extension points",
    "BeanPostProcessors can wrap/modify beans before and after initialization, enabling AOP, annotations and framework integrations.",
    "Use only for framework/infrastructure extension with careful registration ordering and minimal side effects.",
    "A badly designed post-processor affects every matching bean and can introduce startup cycles.",
    """public Object postProcessAfterInitialization(Object bean, String name) {
    return bean;
}""",
    """postProcessBeforeInitialization
initialize
postProcessAfterInitialization
ready bean""",
    "Post-processors run centrally during bean construction and are used by Spring AOP, validation and many framework adapters.",
    "Interview answer: BeanPostProcessor is a container extension point, not ordinary business logic.",
    level="advanced",
)
add(
    "core", "AOP and Events", "Method advice, pointcuts and self-invocation",
    "Pointcuts select join points and advice adds behavior before/after/around method execution.",
    "Keep pointcuts narrow and advice idempotent; measure overhead on hot paths.",
    "Internal method calls on this bypass the proxy and therefore may bypass transaction/security advice.",
    """@Aspect
class AuditAspect {
    @AfterReturning("@annotation(Audited)")
    void audit(JoinPoint join) { }
}""",
    """advice order matters
self-invocation -> refactor target bean
proxy -> method boundary""",
    "Advisor chains choose matching pointcuts and invoke interceptors around proxied method calls.",
    "Interview answer: self-invocation bypass is a proxy boundary issue and is usually solved by refactoring, not forcing the aspect.",
)
add(
    "core", "Data and Transactions", "@Transactional boundaries and propagation",
    "Spring manages transactional resources through configured PlatformTransactionManager and intercepts annotated public bean methods.",
    "Put transaction boundaries at service/use-case boundaries and choose propagation/isolation consciously.",
    "Unchecked/checked exception rules, self-invocation, async boundaries and separate threads/databases affect commit behavior.",
    """@Transactional
public void placeOrder(Order order) {
    orders.save(order);
    events.save(OrderEvent.from(order));
}""",
    """transaction manager: database specific
rollback-for: explicit when needed
propagation: REQUIRED default""",
    "TransactionInterceptor begins/joins/commits/rolls back through an active transaction synchronization stack.",
    "Interview answer: @Transactional is proxy-based infrastructure and works at method boundaries on managed beans.",
)


add(
    "boot", "Startup", "Spring Boot auto-configuration",
    "Boot evaluates classpath, properties and existing beans to provide conditional defaults.",
    "Use starters for common integrations and override one bean/property only when the default is wrong.",
    "Auto-configuration hides complexity; diagnose with conditions report rather than guessing.",
    """@AutoConfiguration
@ConditionalOnClass(MessageBroker.class)
@ConditionalOnMissingBean(MessageClient.class)
class BrokerAutoConfiguration { }""",
    """spring.autoconfigure.exclude
--debug
Actuator /conditions endpoint when enabled""",
    "Imports and OnClass/OnBean/OnProperty conditions register candidate bean definitions during context refresh.",
    "Interview answer: auto-configuration is conditional bean configuration that backs off when application intent exists.",
)
add(
    "boot", "Startup", "spring.factories and AutoConfiguration.imports",
    "Boot discovers auto-configuration through metadata rather than requiring application imports for every module.",
    "Publish auto-config in a starter module and register conditions/import classes correctly.",
    "Unordered auto-config and missing @AutoConfiguration metadata cause unpredictable startup.",
    """META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports
com.example.autoconfig.MessagingAutoConfiguration""",
    """AutoConfigurationImportSelector -> metadata -> ordered configuration classes""",
    "Boot's import selector reads registered auto-configuration classes and evaluates conditions/order.",
    "Interview answer: starters bring dependencies; auto-configuration imports and conditions create beans.",
)
add(
    "boot", "Embedded Runtime", "Embedded Tomcat, Jetty and Undertow",
    "Boot embeds a servlet/reactive server and starts it from the application artifact.",
    "Choose server from workload, shutdown, thread/connection behavior and organization standards.",
    "Switching server by dependency alone can leave unsupported tuning and behavior assumptions.",
    """server.port: 8080
server.shutdown: graceful
spring.lifecycle.timeout-per-shutdown-phase: 30s""",
    """web app -> embedded servlet/reactive server -> port/threads/timeouts -> graceful stop""",
    "Boot detects web stack and configures a WebServerFactory, then starts/stops it with ApplicationContext lifecycle.",
    "Interview answer: embedded server simplifies packaging but remains a production component requiring tuning and health behavior.",
)
add(
    "boot", "Operations", "Spring Boot Actuator",
    "Actuator exposes health, info, metrics, environment and operational endpoints.",
    "Expose only approved endpoints, secure them and use probes/metrics in orchestrators and SRE dashboards.",
    "The environment endpoint can expose sensitive configuration if improperly exposed/secured.",
    """management.endpoints.web.exposure.include: health,info,prometheus
management.endpoint.health.probes.enabled: true""",
    """liveness -> restart decision
readiness -> traffic decision
prometheus -> metrics scrape""",
    "Actuator auto-configures endpoint beans and web/JMX exposure based on dependencies and properties.",
    "Interview answer: Actuator is an operations surface and must be scoped like any administrative API.",
)
add(
    "boot", "Packaging", "Executable jar, layers and native image",
    "Boot packages app/classes/dependencies as a runnable artifact and can expose layered jar layout or native image tooling.",
    "Use layered jars for Docker cache and native image when startup/resource constraints justify compatibility testing.",
    "A native image is not a drop-in compile target for every reflection/resource pattern.",
    """./mvnw spring-boot:build-image
java -Djarmode=layertools -jar app.jar extract""",
    """artifact options: executable jar, layered jar, container image, native executable""",
    "Boot plugins package launch metadata/dependencies and can prepare optimized layers/image buildpacks.",
    "Interview answer: select packaging from deployment platform, startup and reflection/native compatibility requirements.",
)
add(
    "boot", "Testing", "Spring Boot test slices",
    "Test slices load only the relevant Spring infrastructure to keep feedback faster than a full application context.",
    "Use unit tests for logic, slice tests for wiring/serialization and full integration tests for critical end-to-end paths.",
    "Overusing @SpringBootTest hides slow startup and environment dependencies.",
    """@WebMvcTest(OrderController.class)
class OrderControllerTest {
    @MockitoBean OrderService service;
}""",
    """@WebMvcTest, @DataJpaTest, @JsonTest, @SpringBootTest
replace only real boundaries, not all context behavior""",
    "Test bootstrap selects auto-config fragments and context customization for the chosen slice.",
    "Interview answer: choose the narrowest Spring test slice that proves the integration risk.",
)


add(
    "web", "Spring MVC", "DispatcherServlet request pipeline",
    "DispatcherServlet is the front controller that routes requests through handler mappings, interceptors, argument resolvers, controllers, advice and view/message conversion.",
    "Use focused controllers, centralized exception advice and serializer/filter boundaries.",
    "Business logic in filters/controllers/interceptors makes ordering and errors difficult to reason about.",
    """@RestControllerAdvice
class ApiErrors {
    @ExceptionHandler(NotFoundException.class)
    ProblemDetail handle(NotFoundException error) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.NOT_FOUND, error.getMessage());
    }
}""",
    """request -> DispatcherServlet -> handler -> service -> HttpMessageConverter -> response""",
    "HandlerMapping selects a method; adapters invoke it; argument resolvers build inputs; converters encode output.",
    "Interview answer: MVC centralizes routing and adaptation around DispatcherServlet while controllers stay thin.",
)
add(
    "web", "Spring MVC", "Validation and content negotiation",
    "Jakarta Validation constrains request DTOs and content negotiation chooses accepted/produced representations.",
    "Validate at API boundaries, define canonical JSON contract and return a stable error shape.",
    "Using entities as request models couples public API to persistence and can bypass validation intent.",
    """public record CreateOrder(
  @NotBlank String customerId,
  @NotNull @Positive BigDecimal amount
) {}
@PostMapping(consumes="application/json", produces="application/json")""",
    """validation: fail before service call
content negotiation: accept/produce explicit""",
    "RequestResponseBodyMethodProcessor resolves body/validation and invokes HttpMessageConverters.",
    "Interview answer: DTO validation and converters define a controlled boundary before domain logic.",
)
add(
    "web", "Reactive Web", "WebFlux and Reactor",
    "WebFlux supports reactive, non-blocking request pipelines and uses Reactor types for asynchronous backpressure.",
    "Choose it for I/O-bound, reactive-stack applications and avoid blocking without an intentional bridge.",
    "A single blocking JDBC/CPU call can stall event-loop workers and erase reactive benefits.",
    """@GetMapping("/orders/{id}")
Mono<Order> get(@PathVariable String id) {
    return repository.findById(id);
}""",
    """reactive adapter stack end-to-end
blocking work -> bounded elastic scheduler only if necessary""",
    "WebFlux builds a reactive execution chain; subscription drives non-blocking operators and server event-loop callbacks.",
    "Interview answer: WebFlux requires reactive persistence/clients/flow control, not only changing return types.",
)
add(
    "web", "API Design", "OpenAPI and versioned APIs",
    "Springdoc/OpenAPI can derive an API specification from controller/DTO/validation metadata.",
    "Treat the OpenAPI contract as a reviewed artifact and test backward compatibility/deprecations.",
    "Generated docs reflect annotations, not necessarily actual policy or consumer expectations.",
    """@Operation(summary = "Create order")
@ApiResponse(responseCode = "202")
@PostMapping("/api/v2/orders")""",
    """openapi artifact generated in CI
breaking-change contract check required""",
    "Springdoc introspects handler methods/models and renders OpenAPI, while CI can compare schema changes.",
    "Interview answer: OpenAPI supports contract design and review but does not replace consumer compatibility tests.",
)
add(
    "web", "HTTP Clients", "RestClient and WebClient",
    "Spring RestClient provides synchronous fluent HTTP; WebClient supports reactive request pipelines.",
    "Use timeout, base URL, codecs and error strategy per dependency; never use an infinite default wait.",
    "HTTP retries can duplicate POST side effects without idempotency.",
    """RestClient client = RestClient.builder()
    .baseUrl("https://inventory").build();
Inventory inventory = client.get().uri("/sku/{id}", id)
    .retrieve().body(Inventory.class);""",
    """connect/read timeout
error decoder
retry only idempotent/approved
propagate trace/correlation""",
    "Client builders create reusable codec/auth/interceptor pipelines; exchange functions execute requests and map failures.",
    "Interview answer: RestClient/WebClient wrap transport, codecs and filters; business retry/idempotency remains explicit.",
)


add(
    "data", "Persistence", "Spring Data repositories",
    "Spring Data derives repository implementations for CRUD/query methods while preserving domain and persistence boundaries.",
    "Use repositories inside service use cases; custom queries for meaningful access patterns.",
    "A method name with multiple joins/order clauses can become less readable than an explicit @Query/Specification.",
    """public interface OrderRepository extends JpaRepository<Order, String> {
    List<Order> findByStatusAndCustomerId(OrderStatus status, String customerId);
}""",
    """repository proxy implements interface at startup
query derivation validates name semantics""",
    "RepositoryFactoryBean/proxies inspect method metadata and delegate to CRUD/query executors.",
    "Interview answer: Spring Data removes boilerplate but does not remove query, transaction or domain-model design.",
)
add(
    "data", "Persistence", "JPA, Hibernate and entity lifecycle",
    "JPA entities transition through transient, managed, detached and removed states under an EntityManager.",
    "Model aggregates and fetch strategy intentionally; use transaction boundaries and test SQL/N+1 behavior.",
    "Lazy access outside persistence context and broad eager relationships cause runtime failures or performance cliffs.",
    """@Entity
class OrderEntity {
    @Id String id;
    @Version long version;
}""",
    """persistence context is scoped to transaction
version -> optimistic locking
SQL inspection -> required""",
    "EntityManager tracks managed state, dirty checking and flush/commit interactions behind repository methods.",
    "Interview answer: JPA correctness depends on entity state, transaction scope, fetching and versioning.",
)
add(
    "data", "Transactions", "Optimistic locking and database concurrency",
    "Optimistic locking detects stale updates using version or timestamp without holding a long database lock.",
    "Use @Version for normal contention and catch/recover conflict with clear user retry semantics.",
    "Optimistic exceptions can be wrapped by framework layers; retries must respect idempotency/business state.",
    """@Version
private long version;""",
    """update where version = expected
0 rows -> OptimisticLockException""",
    "Persistence provider includes version in update and throws when no matching row was changed.",
    "Interview answer: optimistic locking assumes low conflict and detects/rejects stale writes.",
)
add(
    "data", "Migrations", "Flyway and Liquibase",
    "Migration tools apply ordered, tracked database changes as a controlled deployment concern.",
    "Run migration as a separate job or carefully ordered startup with compatibility/rollback plan.",
    "Automatic destructive migration at every replica startup can race or remove data needed by rolling versions.",
    """V12__add_order_status.sql
ALTER TABLE orders ADD COLUMN status varchar(30);""",
    """expand -> deploy compatible app -> backfill -> verify -> contract later""",
    "Migration runners track applied checksums/versions and execute pending scripts before or during deployment strategy.",
    "Interview answer: database migration release order must match rolling application compatibility.",
)
add(
    "data", "Caching", "Spring Cache and Redis",
    "Spring cache annotations abstract lookup/storage around methods; Redis is one distributed implementation.",
    "Cache stable expensive reads with TTL/version/key policy and monitor hit ratio/staleness.",
    "Caching mutable domain state without invalidation can create correctness/security issues.",
    """@Cacheable(value = "customer", key = "#id")
public Customer find(String id) { return repository.find(id); }""",
    """TTL + key version
invalidate after update
cache-aside != source of truth""",
    "CacheInterceptor wraps the target bean method and reads/stores through CacheManager implementations.",
    "Interview answer: cache abstraction changes where data is served, not which data is authoritative.",
)
add(
    "data", "NoSQL", "Spring Data MongoDB and Redis repositories",
    "Spring Data adapters provide domain-oriented APIs for document/cache/key-value stores.",
    "Choose indexes, data model and consistency/TTL from access patterns rather than ORM habits.",
    "A Mongo/Redis repository abstraction does not make the system transactionally identical to a relational database.",
    """@Document("orders")
record OrderDocument(String id, String customerId) {}
interface OrderDocuments extends MongoRepository<OrderDocument,String> {}""",
    """Mongo indexes, consistency and write concern
Redis TTL/eviction and cluster slots""",
    "Store-specific repositories and templates adapt mapping/conversion to driver operations.",
    "Interview answer: keep repository consistency but understand and test store-specific transaction/index/scaling semantics.",
)
add(
    "data", "Reactive Data", "Spring Data R2DBC and reactive transaction",
    "R2DBC provides reactive SQL access for applications that intentionally use the reactive stack.",
    "Use it with reactive HTTP/services and bounded backpressure; avoid blocking drivers in event-loop flow.",
    "Using a reactive return type with hidden blocking JDBC eliminates the benefits and can stall workers.",
    """Mono<Order> findById(String id);
@Transactional
Mono<Void> transfer() { }""",
    """reactive database driver end-to-end
transaction context in subscriber chain""",
    "Reactive transaction synchronization flows through Reactor Context rather than a thread-local transaction.",
    "Interview answer: reactive data requires reactive drivers and careful transaction context propagation.",
    level="advanced",
)


add(
    "security", "Core", "SecurityFilterChain",
    "Spring Security defines a chain of servlet/reactive filters that authenticate, authorize and protect requests.",
    "Declare public/authenticated routes, stateless or session behavior and exception handling explicitly.",
    "Putting one global permitAll or broad CSRF/CORS exception defeats perimeter assumptions.",
    """@Bean
SecurityFilterChain security(HttpSecurity http) throws Exception {
    return http.authorizeHttpRequests(a -> a
        .requestMatchers("/actuator/health").permitAll()
        .anyRequest().authenticated())
      .build();
}""",
    """request -> filters -> authentication -> authorization -> controller""",
    "FilterChainProxy invokes the matching SecurityFilterChain; filters create SecurityContext and access decision data.",
    "Interview answer: security is a filter chain selecting authentication and authorization policy before the endpoint.",
)
add(
    "security", "Identity", "OAuth2, OIDC and JWT resource servers",
    "Spring supports OAuth2 clients and resource-server token validation for OIDC/JWT/JWK flows.",
    "Use trusted issuer, audience and scopes/roles mapping; avoid accepting unsigned or wrong-audience tokens.",
    "Decoding JWT is not validation; signature, issuer, expiry and audience checks are mandatory.",
    """@Bean
SecurityWebFilterChain security(ServerHttpSecurity http) {
    http.oauth2ResourceServer(o -> o.jwt(Customizer.withDefaults()));
    return http.build();
}""",
    """issuer-uri: trusted
audience: application
roles/scopes: explicit mapping""",
    "JwtDecoder validates cryptographic claims and JwtAuthenticationConverter maps token attributes to authentication.",
    "Interview answer: verify token trust/claims before mapping scope/role to application authorization.",
)
add(
    "security", "Authorization", "Method security and domain authorization",
    "Method security protects service/domain operations independently from HTTP route matching.",
    "Use @PreAuthorize for service-level ownership/role checks and retain HTTP policy at the edge.",
    "Route authorization alone does not protect internal or non-HTTP invocations.",
    """@PreAuthorize("hasRole('ADMIN') or #order.customerId == authentication.name")
public void cancel(Order order) { }""",
    """method expressions: test/validate carefully
defense in depth: HTTP + service/domain""",
    "Spring AOP intercepts authorized methods and evaluates expressions through a MethodSecurityInterceptor/authorization manager.",
    "Interview answer: method security is needed because the same domain operation may be invoked outside the controller.",
)
add(
    "security", "Web Protection", "CSRF, CORS and headers",
    "CSRF protects browser-cookie actions, CORS controls browser cross-origin access and security headers reduce client threats.",
    "Disable CSRF only for stateless token APIs with clear reasoning; configure exact CORS origins/methods and secure headers.",
    "Enabling any-origin credentials or global CSRF disable broadens browser attack paths.",
    """http.csrf(csrf -> csrf.csrfTokenRepository(
    CookieCsrfTokenRepository.withHttpOnlyFalse()));
http.cors(c -> c.configurationSource(corsSource));""",
    """CORS: exact origins
CSRF: depends on cookie/session auth
headers: CSP/frame options/HTTPS""",
    "Filters apply CORS/CSRF/header policies before/after authentication according to request strategy.",
    "Interview answer: CORS is a browser access control; CSRF is a request-forgery defense and is tied to credential model.",
)
add(
    "security", "Testing", "MockMvc, security tests and test identities",
    "Spring Security test support creates authenticated principals and validates route/method authorization.",
    "Test denied/allowed cases and token/role semantics, not only successful calls.",
    "A MockMvc test with globally disabled filters can miss the real security configuration.",
    """@WithMockUser(roles = "ADMIN")
mockMvc.perform(post("/orders/42/cancel"))
    .andExpect(status().isOk());""",
    """negative and positive cases
real JWT converter tests for claims/issuer edge cases""",
    "SecurityMockMvcRequestPostProcessors populate the request security context and evaluate configured filters.",
    "Interview answer: authorization must be proven with both allowed and denied identities/claims.",
)


add(
    "cloud", "Spring Cloud", "Config Server and externalized configuration",
    "Spring Cloud Config centralizes versioned application configuration distributed to clients.",
    "Use environment/repo separation, secret references, bootstrap behavior and refresh policy carefully.",
    "A config server is not a secret vault and dynamic refresh can create inconsistent replicas if unbounded.",
    """spring.config.import=optional:configserver:
spring.cloud.config.uri=https://config.example
spring.application.name=orders""",
    """config version/commit visible
secrets from secret manager
refresh strategy controlled""",
    "Bootstrap/config data loaders fetch and merge environment property sources before bean binding.",
    "Interview answer: config centralization improves versioning but secret management and rollout consistency are separate.",
)
add(
    "cloud", "Discovery and Gateway", "Spring Cloud Gateway",
    "Gateway routes, filters and transforms external/internal HTTP traffic to backend services.",
    "Use route predicates, filters, rate limiting and consistent auth/tracing; keep business policy in services too.",
    "A gateway becomes a single shared failure/security/performance bottleneck if oversized and weakly isolated.",
    """routes:
- id: orders
  uri: lb://orders
  predicates: [Path=/api/orders/**]""",
    """gateway: auth/limits/routing
service: domain authorization
discovery/load balancing optional""",
    "Gateway handler mappings match requests and execute route/filter chains through discovery/load balancer clients.",
    "Interview answer: gateway is an edge/API concern, not a replacement for domain authorization or service resilience.",
)
add(
    "cloud", "Resilience", "Resilience4j circuit breaker, retry and bulkhead",
    "Resilience components limit repeated failures, concurrency and time spent waiting on dependencies.",
    "Use circuit breaker for unstable dependencies, bulkhead for resource isolation, timeout for deadlines and retry only safe/idempotent actions.",
    "Stacking retries at client/gateway/service layers multiplies load and latency.",
    """@CircuitBreaker(name = "inventory", fallbackMethod = "fallback")
@Bulkhead(name = "inventory")
Inventory check(String sku) { }""",
    """timeout < circuit window
retry budget one layer
fallback should be safe/explicit""",
    "Aspect/decorator integrates state machines, semaphores/threads and metrics around method/function calls.",
    "Interview answer: retry, timeout, circuit breaker and bulkhead solve different failure modes and must be budgeted together.",
)
add(
    "cloud", "Observability", "Micrometer, OpenTelemetry and distributed tracing",
    "Micrometer metrics and OpenTelemetry tracing correlate service request, messaging, database and external dependency behavior.",
    "Use low-cardinality stable tags, sanitize payloads and connect service/version/release metadata.",
    "High-cardinality tags and full request payload traces destroy cost/operability/privacy.",
    """management.tracing.sampling.probability: 0.1
management.metrics.tags.service: orders
management.metrics.tags.version: ${APP_VERSION}""",
    """metrics -> trends/SLO
traces -> causal path
logs -> event details with correlation""",
    "Observation/filter instrumentation creates spans/meters and propagates trace context over supported clients/messages.",
    "Interview answer: metrics answer how much/often, traces where/why, logs what happened in detail.",
)
add(
    "cloud", "Kubernetes", "Spring Cloud Kubernetes and service identity",
    "Spring Cloud Kubernetes can read ConfigMap/Secret/service metadata and integrate discovery with a cluster.",
    "Prefer platform DNS/Gateway and managed config when possible; use service account/workload identity for cloud access.",
    "Reading every Secret or relying on automatic discovery can weaken explicit ownership and RBAC.",
    """spring.cloud.kubernetes.config.enabled: true
spring.cloud.kubernetes.secrets.enabled: false""",
    """application -> Kubernetes DNS/Gateway
ConfigMap labels/selectors
cloud auth -> Pod workload identity""",
    "Kubernetes clients/watchers populate property/instance information from approved RBAC-visible resources.",
    "Interview answer: Spring integration uses Kubernetes metadata/config while actual platform networking/security remains Kubernetes/cloud responsibility.",
)


add(
    "ai", "Foundations", "Why Spring AI",
    "Spring AI provides model/client abstractions, prompt/message APIs, vector store integration, advisors and evaluation/observability patterns inside Spring applications.",
    "Build AI features using application conventions, dependency injection, configuration and existing Spring operations/security.",
    "An AI abstraction does not remove provider policy, model uncertainty, data governance or tool authorization.",
    """ChatClient chatClient;
String answer = chatClient.prompt()
    .user("Summarize this approved order")
    .call()
    .content();""",
    """spring.ai:
  model selection
  api key environment reference
  observation enabled""",
    "ChatClient/advisors wrap prompts, provider clients, model options and message/tool execution in a Spring-managed pipeline.",
    "Interview answer: Spring AI integrates AI capabilities into the Spring programming/operations model; it is not the model itself.",
)
add(
    "ai", "Chat and Models", "ChatClient and ChatModel",
    "ChatClient is the fluent application API; ChatModel represents the provider-neutral model invocation boundary.",
    "Use ChatClient for request construction and response parsing; configure a supported provider adapter/model explicitly.",
    "A model name is not a capability guarantee; provider, region, version and safety/model option changes matter.",
    """ChatResponse response = chatClient.prompt()
    .system("Use only supplied evidence.")
    .user("Explain the deployment")
    .call()
    .chatResponse();""",
    """model: provider-approved
temperature: task-dependent
maxTokens: bounded""",
    "Request/advisor chain converts Prompt messages/options to ChatModel and provider responses.",
    "Interview answer: ChatModel is the provider boundary; ChatClient is the higher-level fluent application interface.",
)
add(
    "ai", "Prompt Engineering", "Prompt templates and structured output",
    "Prompt templates combine controlled instructions/variables, and structured output maps responses into Java types.",
    "Keep trusted instructions separate from untrusted document/user content and validate the resulting schema/domain constraints.",
    "Schema-valid JSON can still contain unsupported or false facts.",
    """record Risk(String severity, String reason) {}
Risk risk = chatClient.prompt()
    .user("Assess: {text}".replace("{text}", evidence))
    .call().entity(Risk.class);""",
    """template versioned with app
trusted system instructions
output schema -> domain validation""",
    "PromptTemplate renders variables; structured output converters guide schema and parse the provider response.",
    "Interview answer: structured output constrains shape, not truth or authority.",
)
add(
    "ai", "Embeddings and RAG", "EmbeddingModel and VectorStore",
    "Embedding models map content to vectors; a VectorStore retrieves similar chunks for retrieval-augmented generation.",
    "Chunk, embed and index approved documents with metadata/ACL and retrieve task-relevant evidence.",
    "Similarity is not authority, and vector indexes can retain stale/deleted content if ingestion is not governed.",
    """List<Document> hits = vectorStore.similaritySearch(
    SearchRequest.query(question).withTopK(4));""",
    """document metadata: source, tenant, version, acl
index update/delete pipeline required""",
    "EmbeddingModel writes vectors; VectorStore filters/searches documents, then ChatClient consumes selected context.",
    "Interview answer: RAG quality starts with chunking, ACL/freshness and retrieval evidence, not only the model prompt.",
)
add(
    "ai", "RAG", "QuestionAnswerAdvisor",
    "An advisor augments chat prompts with retrieved context or other policy before provider invocation.",
    "Compose retrieval, instructions and output policy as a reusable advisor chain.",
    "Advisors must label untrusted retrieved text and must not convert an injection into a tool instruction.",
    """ChatClient client = ChatClient.builder(model)
    .defaultAdvisors(new QuestionAnswerAdvisor(vectorStore))
    .build();""",
    """advisor order is explicit
retrieval output treated as untrusted data""",
    "Advisors intercept ChatClient requests/responses and augment context or validate behavior around the provider call.",
    "Interview answer: advisors are composable request/response middleware for retrieval, memory or policy.",
)
add(
    "ai", "Tools", "Tool/function calling in Spring AI",
    "Spring can expose annotated Java methods as tools the model may request; application code must validate/authorize and execute them.",
    "Keep tools narrow, side-effect controls explicit and high-impact operations behind human approval.",
    "The model proposing a tool call is not authorization and can be manipulated by prompt/retrieved content.",
    """@Tool(description = "Get approved order status")
public OrderStatus getOrder(@ToolParam(description = "order ID") String id) {
    authorization.requireRead(id);
    return orders.status(id);
}""",
    """tool allowlist: task-specific
authorization: outside model
side effects: approval gate""",
    "ToolCallingManager resolves requested tools, invokes application methods and sends results back for a continued model turn.",
    "Interview answer: tool declaration supports model selection; Java code owns validation, authorization and execution.",
    level="advanced",
)
add(
    "ai", "Evaluation", "Spring AI evaluation and model comparison",
    "Evaluation uses representative tasks/datasets and deterministic/model/human graders to compare quality, safety, latency and cost.",
    "Version prompt/model/tool config together and block regressions across task categories.",
    "A single happy-path example or the same model evaluating itself is not sufficient evidence.",
    """EvaluationRequest request = new EvaluationRequest(
    testCases, List.of(groundednessEvaluator, taskSuccessEvaluator)
);
EvaluationResult result = evaluator.evaluate(request);""",
    """release manifest: model+prompt+tools+data+eval
thresholds: task-specific
adversarial/missing/conflicting cases""",
    "Evaluation APIs build/score responses against datasets and criteria while the release pipeline compares to a baseline.",
    "Interview answer: AI release quality is evaluated as a versioned multi-artifact system, not only model choice.",
)


add(
    "aws", "Spring on AWS", "Spring Cloud AWS configuration and credential chain",
    "Spring Cloud AWS configures AWS service clients and integrates credentials/parameters/regions with Spring applications.",
    "Use workload IAM/default provider chain and environment-specific region/endpoints; avoid static keys.",
    "A developer credential and localstack endpoint can accidentally flow into production if profile/property separation is weak.",
    """AwsCredentialsProvider provider = DefaultCredentialsProvider.create();
Region region = Region.US_EAST_1;""",
    """cloud.aws.credentials.use-default-aws-credentials-chain: true
cloud.aws.region.static: us-east-1""",
    "Auto-configuration builds Spring-managed clients around credential/region providers and optional property/endpoint overrides.",
    "Interview answer: Spring Cloud AWS configures clients; IAM credential scope and region remain deployment responsibilities.",
)
add(
    "aws", "Storage", "S3 with Spring Cloud AWS / SDK",
    "S3 clients provide durable object upload/download/list/versioning/presigned URL operations.",
    "Use streaming/multipart for large files, server-side encryption/policy and scoped bucket/prefix identity.",
    "Presigned URLs and bucket names are capabilities; wrong expiry or public ACL settings can expose data.",
    """S3Template s3;
s3.upload("documents", key, inputStream);""",
    """bucket: application owned
KMS: per policy
multipart: large files
presigned URL: short expiry""",
    "S3 integration selects bucket/key operations and can use the SDK client/transfer manager under Spring configuration.",
    "Interview answer: S3 is object storage; use key policy, IAM, multipart and lifecycle/retention.",
)
add(
    "aws", "Messaging", "SQS and SNS with Spring",
    "Spring Cloud AWS supports SQS listeners and SNS publishing with Java serialization/templates.",
    "Use SQS for durable work/consumer retry and SNS-to-SQS for fan-out; configure DLQ, visibility and acknowledgement.",
    "A listener can redeliver; idempotency and visibility timeout must cover processing time.",
    """@SqsListener("orders")
void consume(OrderCreated event) { service.process(event); }
snsTemplate.sendNotification("order-events", event, "created");""",
    """MessageGroupId for FIFO
visibility timeout > p99
DLQ max receive count""",
    "Listener containers poll SQS and map messages; SNS publishes events to subscribers/topics.",
    "Interview answer: SNS fans out, SQS buffers/consumes, Spring listener owns acknowledgement/retry mapping.",
)
add(
    "aws", "Data", "DynamoDB and Spring Data DynamoDB alternatives",
    "DynamoDB is a key-value/document managed service with partition/access-pattern design; Spring integration can map documents or use the SDK directly.",
    "Design keys/indexes from access patterns, use conditional updates and control capacity/on-demand.",
    "Relational queries/joins and frequent scans do not translate safely to DynamoDB.",
    """DynamoDbEnhancedClient enhanced = DynamoDbEnhancedClient.create();
DynamoDbTable<OrderDocument> table = enhanced.table("Orders",
    TableSchema.fromBean(OrderDocument.class));""",
    """partition key: tenant/order
sort key: version
GSI: approved query
conditional write: idempotency""",
    "Enhanced client maps annotated Java documents to item/attribute operations and conditional writes.",
    "Interview answer: DynamoDB design starts from key/access patterns, not JPA entity relationships.",
)
add(
    "aws", "Secrets and Config", "Secrets Manager and Parameter Store",
    "Spring integrations can resolve secrets/config from managed AWS stores during application startup or refresh.",
    "Use identity-based access, version/rotation and explicit cache/refresh; avoid writing secrets into config exports.",
    "A dynamic refresh can expose mixed configuration to running replicas without coordination.",
    """@Value("${spring.datasource.password}")
String password;""",
    """spring.config.import=aws-secretsmanager:prod/orders/db
rotation policy: platform-owned
read IAM: exact ARN""",
    "Config Data/parameter resolvers load referenced values before property binding and bean configuration.",
    "Interview answer: secret retrieval is identity and lifecycle management, not property placeholder magic.",
)
add(
    "aws", "Compute", "ECS/EKS/Lambda with Spring Boot",
    "Spring Boot packages Java services for containers/EKS/ECS or function adapters where cold start/capability fits.",
    "Use Actuator probes, JVM/container sizing, workload IAM and image/config separation; reduce Lambda cold-start surface.",
    "One runtime architecture does not fit stateful, high-throughput and event/HTTP workloads equally.",
    """ENTRYPOINT ["java","-XX:MaxRAMPercentage=60","-jar","app.jar"]""",
    """ECS/EKS: workload role
Lambda: handler/adapter
health/metrics: platform integrated""",
    "Boot runtime remains the application; platform supplies scheduling, identity, networking, health and scaling.",
    "Interview answer: select ECS/EKS/Lambda from lifecycle/concurrency/state, not from Java syntax preference.",
)
add(
    "aws", "Testing", "LocalStack and Testcontainers for AWS integrations",
    "LocalStack/Testcontainers can emulate selected AWS APIs for local integration tests.",
    "Test IAM-adjacent configuration, request shape and SDK behavior, then retain targeted real-service contract tests.",
    "An emulator may not match quotas, eventual consistency, IAM or provider-specific edge behavior.",
    """@Container
static LocalStackContainer aws = new LocalStackContainer(...).withServices(S3, SQS);""",
    """integration tests: emulator
selected contract tests: approved test AWS account""",
    "Spring test properties redirect SDK endpoint/region into an ephemeral container while preserving client integration.",
    "Interview answer: emulators improve feedback; they do not prove real IAM/region/service limits.",
)


add(
    "azure", "Identity", "Managed Identity and DefaultAzureCredential in Spring",
    "Azure integrations use a credential chain/Managed Identity to obtain short-lived access tokens.",
    "Let workload identity authenticate to Service Bus, Key Vault, Storage and other services without copied keys.",
    "A default chain can choose a developer identity locally and workload identity in cloud; tests must make selected identity explicit.",
    """TokenCredential credential = new DefaultAzureCredentialBuilder().build();""",
    """az identity enabled on workload
RBAC: service-specific data roles
local dev: Azure CLI/approved credential""",
    "Azure Identity attempts configured credential types and supplies access tokens to data-plane SDK clients.",
    "Interview answer: Managed Identity removes secret distribution, but RBAC data-plane roles still constrain access.",
)
add(
    "azure", "Messaging", "Service Bus and Event Hubs with Spring",
    "Spring Azure supports Service Bus listeners and Event Hubs/event messaging with Azure identity.",
    "Use Service Bus for enterprise queues/sessions and Event Hubs for partitioned high-volume event ingestion.",
    "Partition/session semantics, checkpoint storage and DLQ/error handling remain application/platform configuration.",
    """@ServiceBusListener(destination = "orders")
void consume(String event) { process(event); }""",
    """credential: Managed Identity
checkpoint store: Blob for Event Hubs
DLQ policy: configured""",
    "Spring messaging listeners adapt Azure SDK receivers into Java methods while identities authorize the namespace.",
    "Interview answer: Service Bus focuses enterprise broker operations; Event Hubs focuses partitioned event stream ingestion.",
)
add(
    "azure", "Storage", "Blob, Queue and Data Lake Storage",
    "Azure Storage clients provide object/blob and simple queue APIs, with managed identity/RBAC and hierarchical namespace options.",
    "Use Blob for large object content, Queue only for simple work semantics and ADLS for lake-style paths/ACL.",
    "Storage account capability and data-plane role differ from management-plane Owner/Contributor.",
    """BlobClient client = new BlobClientBuilder()
    .credential(new DefaultAzureCredentialBuilder().build())
    .endpoint(endpoint).containerName(bucket).blobName(key).buildClient();""",
    """Storage Blob Data Contributor: only if write needed
Queue roles: separate
lifecycle/versioning: policy""",
    "Azure Storage clients build requests with TokenCredential and data-plane endpoint policy/retry.",
    "Interview answer: select Blob/ADLS/Queue by data access semantics and assign data-plane roles explicitly.",
)
add(
    "azure", "Data", "Cosmos DB, SQL and Spring Data",
    "Azure Cosmos SDK/Spring Data maps containers/items while Azure SQL remains relational/JDBC connectivity.",
    "Choose partition key/consistency/throughput from Cosmos access patterns or relational constraints/transactions for SQL.",
    "A repository interface cannot erase partition cost, RU consumption or Cosmos eventual session consistency choices.",
    """@Container(containerName = "orders")
record OrderDocument(@Id String id, String tenantId) {}""",
    """Cosmos partition: /tenantId
consistency: session/default
SQL: JDBC/JPA transaction semantics""",
    "Spring Data adapters convert domain repositories to SDK/JDBC operations with store-specific mapping/queries.",
    "Interview answer: Cosmos is key-partitioned globally distributed data; Azure SQL is relational/JDBC and transaction-centric.",
)
add(
    "azure", "Secrets", "Key Vault and configuration import",
    "Spring Azure can bind secrets/certificates from Key Vault under workload identity into application property/configuration paths.",
    "Reference by secret name/URI and control which application identity can get/list/use secrets.",
    "Reading every secret in a vault is broader than application runtime needs and complicates least privilege.",
    """SecretClient client = new SecretClientBuilder()
    .vaultUrl(vaultUrl)
    .credential(credential)
    .buildClient();""",
    """managed identity
Key Vault Secrets User
secret refresh/rotation policy""",
    "Configuration/SDK clients acquire a token and fetch only allowed secret/certificate resources.",
    "Interview answer: Key Vault protects objects and audit; Managed Identity/RBAC controls who can retrieve them.",
)
add(
    "azure", "Compute", "App Service, Container Apps and AKS",
    "Spring Boot can run on PaaS App Service/Container Apps or container orchestrated AKS.",
    "Use slots/revisions/probes for safe delivery and workload identity/service bindings for Azure resources.",
    "Choosing PaaS or AKS changes operational responsibility, networking, scaling and identity integration.",
    """ENTRYPOINT ["java","-XX:MaxRAMPercentage=60","-jar","app.jar"]""",
    """App Service: slot
Container Apps: revision/traffic
AKS: Deployment/Gateway/workload identity""",
    "Spring remains application runtime; platform supplies deployment unit, scale, health and managed identity.",
    "Interview answer: choose App Service/Container Apps/AKS from orchestration/control and operational requirements.",
)
add(
    "azure", "Observability", "Application Insights and Azure Monitor",
    "Application Insights/OpenTelemetry integrates requests, dependencies, metrics, logs and live Spring service telemetry.",
    "Use connection string as managed configuration, sampling and release tags; sanitize data.",
    "Full prompts/payloads and secrets should not enter traces or logs for convenience.",
    """APPLICATIONINSIGHTS_CONNECTION_STRING: secret reference
service.version: release ID
sampling: task-dependent""",
    """metrics/logs/traces with workspace
alerts on service SLO and dependency failures""",
    "Java/OpenTelemetry agent/instrumentation exports telemetry to Azure Monitor with resource attributes.",
    "Interview answer: application insight joins service release, request/dependency path and operational SLO.",
)


add(
    "aws-sdk", "SDK Architecture", "AWS SDK v2 client and service model",
    "AWS SDK v2 uses service clients, request/response builders, credentials, region, endpoint, HTTP client and middleware.",
    "Share thread-safe clients and close/reuse resources; select sync or async client from workload.",
    "Creating a new client per request wastes connection pools, retries and memory.",
    """S3Client s3 = S3Client.builder()
    .region(Region.US_EAST_1)
    .credentialsProvider(DefaultCredentialsProvider.create())
    .build();""",
    """one reusable client per configuration
region/endpoint and profile explicit
close at application lifecycle end""",
    "Service client assembles request through marshalling/interceptors, auth signer, retry/HTTP pipeline and unmarshalling.",
    "Interview answer: SDK v2 client architecture separates identity, endpoint, HTTP transport, retry and modeled service calls.",
)
add(
    "aws-sdk", "Credentials", "DefaultCredentialsProvider and credential scope",
    "The default provider chain resolves workload/role/CLI/profile/environment credentials according to environment and SDK rules.",
    "Prefer role/identity and least-privilege policy; make selected role/account explicit in production diagnostics.",
    "Checking access only from a local developer identity does not prove production workload permission.",
    """AwsCredentialsProvider credentials = DefaultCredentialsProvider.create();
StsClient sts = StsClient.builder().credentialsProvider(credentials).build();
String arn = sts.getCallerIdentity().arn();""",
    """verify arn at startup health/diagnostics
no secret keys in code
short-lived role credentials""",
    "Credentials provider resolves/cache/refreshes credentials; STS-compatible roles can assume permissions for workload calls.",
    "Interview answer: know exactly which IAM principal SDK clients use and why, not just the endpoint call.",
)
add(
    "aws-sdk", "Pagination", "Paginators and large result sets",
    "AWS SDK v2 paginators hide continuation tokens while preserving bounded iteration.",
    "Use iterables/streams and backpressure rather than loading every page into memory.",
    "Assuming a service call returns all items causes truncation and production failures.",
    """for (ListObjectsV2Response page : s3.listObjectsV2Paginator(request)) {
    page.contents().forEach(processor::handle);
}""",
    """iteration: one page at a time
cancel/limit supported
retry applies per request""",
    "Paginator invokes successive requests with service continuation tokens and yields typed responses.",
    "Interview answer: pagination is service-specific; the SDK helps retain continuation and iteration safely.",
)
add(
    "aws-sdk", "Async", "AWS async clients and CompletableFuture",
    "Async service clients return CompletableFuture and use a shared event-loop/HTTP transport.",
    "Reuse async transport/client, compose futures, set timeouts and avoid blocking event-loop threads.",
    "Calling join inside the async execution thread can deadlock/starve and remove the benefit.",
    """CompletableFuture<GetObjectResponse> future =
    s3Async.getObject(builder -> builder.bucket(bucket).key(key), dest);
future.thenAccept(response -> complete());""",
    """async HTTP client shared
no blocking wait on event loop
timeout/cancel and backpressure""",
    "Async HTTP invokes service, executes response conversion and completes futures; Netty-style transport owns non-blocking IO.",
    "Interview answer: async clients move waiting off caller threads only if the full application chain avoids blocking.",
)
add(
    "aws-sdk", "S3", "S3 transfer, presigned URLs and checksum",
    "S3 operations require key/bucket policy, request integrity, optional encryption and efficient multipart/streaming transfer.",
    "Use transfer manager/streaming for large files and presigned URL only for short scoped access.",
    "Presigning a broad PUT/GET without expiry/content policy creates unintended capability.",
    """PutObjectRequest put = PutObjectRequest.builder()
    .bucket(bucket).key(key).serverSideEncryption("aws:kms").build();
s3.putObject(put, RequestBody.fromFile(file));""",
    """multipart threshold
KMS key policy
presign expiry short""",
    "S3 client signs request and transport performs upload with checksum/multipart where configured.",
    "Interview answer: S3 access is bucket/key IAM plus object state; presigned URL grants time-limited capability.",
)
add(
    "aws-sdk", "Messaging", "SQS and SNS SDK operations",
    "AWS SDK v2 exposes typed queue/topic send/receive/delete/publish operations; Spring integration can adapt them.",
    "Long poll, batch where safe, inspect message attributes and delete only after durable idempotent processing.",
    "Deleting before side effect loses work; failing to set visibility/heartbeat can duplicate while processing.",
    """ReceiveMessageResponse result = sqs.receiveMessage(r -> r
    .queueUrl(queueUrl).waitTimeSeconds(20).maxNumberOfMessages(10));
for (Message message : result.messages()) {
    process(message);
    sqs.deleteMessage(... receiptHandle ...);
}""",
    """visibility > processing
long polling
batch delete only after effects""",
    "SQS request contains queue URL/attributes; response returns receipt handles required for delete/change visibility.",
    "Interview answer: receipt handle, visibility and idempotent effect define SQS consume correctness.",
)
add(
    "aws-sdk", "Data", "DynamoDB enhanced client",
    "DynamoDbEnhancedClient maps Java beans/records to typed items, keys and indexes.",
    "Define key/index attributes and conditional update/versioning; batch and transactions only within service constraints.",
    "A scan or hot partition is expensive at scale; table mapping does not create relational joins.",
    """DynamoDbTable<OrderItem> table = enhanced.table("Orders",
    TableSchema.fromBean(OrderItem.class));
table.updateItem(item);""",
    """partition/sort key design
GSI capacity
optimistic version field""",
    "Enhanced client converts Java item to attribute values and executes DynamoDB typed operations.",
    "Interview answer: DynamoDB SDK abstraction still requires key/query/capacity design.",
)
add(
    "aws-sdk", "Secrets and Security", "Secrets Manager, SSM, KMS and STS",
    "AWS SDK clients retrieve managed secrets/config, envelope encryption context and role identities.",
    "Use exact ARN/policy, token/role scope and KMS context; cache secrets only with rotation behavior.",
    "Listing/fetching every secret or returning decrypted values to logs expands compromise.",
    """String secret = secrets.getSecretValue(
    r -> r.secretId(secretArn)).secretString();""",
    """IAM resource ARN exact
KMS decrypt context
STS caller identity check""",
    "AWS identity signer authorizes each service call; service/KMS enforces resource/key policy.",
    "Interview answer: retrieval, decrypt and token use are distinct IAM/KMS permissions and should be narrow.",
)
add(
    "aws-sdk", "Reliability", "Retry strategy, timeouts and adaptive mode",
    "SDK retry behavior handles eligible throttling/transient failures with backoff, token budget and service-specific metadata.",
    "Set request/api timeout and use idempotent operations; keep application retry layer bounded and observable.",
    "Stacking SDK + application retries multiplies attempts and may duplicate non-idempotent writes.",
    """OverrideConfiguration.builder()
    .retryStrategy(RetryMode.ADAPTIVE_V2)
    .apiCallTimeout(Duration.ofSeconds(10))
    .build()""",
    """transport/attempt timeout
API-call timeout
retry idempotent operations only""",
    "Client pipeline executes retry interceptor per classified HTTP/service response with token/backoff policy.",
    "Interview answer: SDK retry is transport/service aware, but operation idempotency remains the application's concern.",
)
add(
    "aws-sdk", "Testing", "AWS SDK endpoint override and mock/stub testing",
    "AWS SDK clients support endpoint overrides and can be tested against fakes/emulators or higher-level test doubles.",
    "Test marshalling/request headers/error mapping and keep a small real-provider contract path.",
    "Mocking all SDK behavior misses signer, endpoint, IAM and service model differences.",
    """S3Client.builder()
    .endpointOverride(URI.create("http://localhost:4566"))
    .forcePathStyle(true)
    .credentialsProvider(StaticCredentialsProvider.create(...)).build();""",
    """unit: request mock
integration: LocalStack
contract: approved test account if needed""",
    "Endpoint/credential providers alter request path while the modeled client/auth/retry pipeline remains exercised.",
    "Interview answer: emulator tests are useful but are not proof of IAM, quotas or real service semantics.",
)


add(
    "azure-sdk", "SDK Architecture", "Azure Java SDK client hierarchy",
    "Azure SDKs use credential, endpoint, client builder, pipeline policies, request/response models and sync/async clients.",
    "Reuse clients, use builder options and select synchronous versus asynchronous transport deliberately.",
    "A new client per request loses connection pooling/retry configuration and adds overhead.",
    """BlobClient client = new BlobClientBuilder()
    .credential(new DefaultAzureCredentialBuilder().build())
    .endpoint(endpoint)
    .containerName("documents")
    .blobName(key)
    .buildClient();""",
    """single configured builder/client
pipeline options and retry centrally applied""",
    "Builder creates an HTTP pipeline with authentication, retry, telemetry and serialization policies.",
    "Interview answer: credential + endpoint + builder/pipeline define an Azure data-plane client.",
)
add(
    "azure-sdk", "Identity", "DefaultAzureCredential and token scope",
    "DefaultAzureCredential tries approved identity mechanisms and obtains access tokens for Azure service scopes.",
    "Use Managed Identity in Azure and developer credentials locally; assign narrow data-plane roles.",
    "An account may authenticate successfully but still lack the exact Blob/Service Bus/Key Vault data role.",
    """TokenCredential credential = new DefaultAzureCredentialBuilder().build();
AccessToken token = credential.getToken(
    new TokenRequestContext().addScopes("https://vault.azure.net/.default")).block();""",
    """selected identity is observable
scope: service-specific
role: data-plane exact""",
    "Credential returns tokens; service SDK/client sends Bearer tokens according to the service challenge/scope.",
    "Interview answer: authentication obtains identity; Azure RBAC data-plane role grants the resource action.",
)
add(
    "azure-sdk", "Storage", "BlobClient, BlobContainerClient and transfers",
    "Azure Storage SDK separates service/container/blob clients and supports streaming, block upload and listing.",
    "Use streaming/parallel transfer policies and list with continuations; keep data roles and container policy explicit.",
    "Loading large blobs entirely in memory or assuming all list results fit one response causes production failure.",
    """blobClient.upload(BinaryData.fromFile(path), true);
PagedIterable<BlobItem> blobs = containerClient.listBlobs();""",
    """paged list
parallel upload thresholds
lifecycle/tier policy""",
    "Client pipeline serializes REST requests and PagedIterable advances continuation tokens.",
    "Interview answer: choose blob operation and transfer strategy based on object size/list cardinality.",
)
add(
    "azure-sdk", "Messaging", "Service Bus sender, receiver and processor",
    "Service Bus Java SDK provides send/receive clients and ServiceBusProcessorClient for managed message loop/settlement.",
    "Use ProcessorClient for long-running consumer, complete/abandon/dead-letter based on outcome and configure sessions/locks.",
    "Completing before the business effect loses a message; abandoning every poison message creates hot retry.",
    """ServiceBusProcessorClient processor = new ServiceBusClientBuilder()
    .credential(namespace, credential)
    .processor().queueName("orders")
    .processMessage(context -> process(context.getMessage()))
    .processError(context -> observe(context.getException()))
    .buildProcessorClient();""",
    """auto-complete setting intentional
lock renewal where needed
DLQ/exception policy""",
    "Processor manages receive, lock renewal and callback settlement while application decides success/failure.",
    "Interview answer: processor lifecycle wraps receive/settlement; the handler remains responsible for idempotent effect semantics.",
)
add(
    "azure-sdk", "Messaging", "Event Hubs producer, checkpoint and partition context",
    "Event Hubs producers send batches with partition keys; processors checkpoint independent partition ownership.",
    "Choose partition key, batch/event count, checkpoint storage and restart semantics.",
    "Checkpointing per event can cost performance; checkpointing too rarely duplicates more work after failure.",
    """EventDataBatch batch = producer.createBatch(
    new CreateBatchOptions().setPartitionKey(orderId));
batch.tryAdd(new EventData(json));""",
    """ordering key: business aggregate
checkpoint store: Blob
processing batch: bounded""",
    "Event processor claims partitions, receives batches and writes checkpoints for durable consumer progress.",
    "Interview answer: Event Hubs partitioning controls order/scale; checkpoints control replay distance.",
)
add(
    "azure-sdk", "Secrets", "Key Vault SecretClient and CertificateClient",
    "Key Vault Java clients access versioned secrets/certificates/keys over authenticated data-plane APIs.",
    "Grant exact object operation, rotate and cache with validity; keep values out of logs/config output.",
    "Key Vault access does not replace field-level encryption or application secret minimization.",
    """KeyVaultSecret secret = new SecretClientBuilder()
    .vaultUrl(vaultUrl).credential(credential).buildClient()
    .getSecret("db-password");""",
    """Secret Get vs List
certificate/key operation separate
rotation and cache expiry""",
    "Client authenticates, signs requests and maps versioned vault objects to typed Java models.",
    "Interview answer: vault object version, identity role and application cache/rotation define secure use.",
)
add(
    "azure-sdk", "Data", "CosmosClient, database and container",
    "CosmosClient opens SDK endpoints/consistency options; database/container clients operate on items and queries.",
    "Set consistency/connection and partition key correctly; use point reads when possible and query with cross-partition awareness.",
    "Unpartitioned/cross-partition design can increase RU and latency unexpectedly.",
    """CosmosContainer container = client
    .getDatabase("shop").getContainer("orders");
CosmosItemResponse<OrderDoc> result =
    container.readItem(id, new PartitionKey(tenant), OrderDoc.class);""",
    """point read id+partition key
query RU budget
preferred region/consistency""",
    "SDK serializes item model, selects endpoint/region and sends partition/key-specific REST/transport request.",
    "Interview answer: Cosmos performance/cost starts with partition key, consistency and point-read/query choice.",
)
add(
    "azure-sdk", "Resource Management", "Azure Resource Manager clients and deployment",
    "Azure Resource Management Java libraries manage subscriptions/resource groups/services through control-plane APIs.",
    "Separate management-plane deployment identity from application data-plane identity; review deployment/what-if.",
    "Contributor/Owner access in the runtime app is not needed for most data operations.",
    """ResourceManager manager = ResourceManager.authenticate(credential, profile)
    .withSubscription(subscriptionId);
manager.resourceGroups().define("orders-rg").withRegion(Region.US_EAST).create();""",
    """management plane role
deployment identity separate
declarative IaC preferred for repeatability""",
    "ARM clients authenticate to management endpoint and build service resource operations/models.",
    "Interview answer: ARM/management SDK is for infrastructure control; runtime apps should usually use data-plane roles only.",
)
add(
    "azure-sdk", "Paging and Retry", "PagedIterable, polling and retry policy",
    "Azure SDK returns paged iterables and pollers for list/long-running operations while retry policy handles transient transport/service behavior.",
    "Iterate pages lazily, configure timeout/retry and poll state with deadlines.",
    "Waiting without timeout or fetching all pages into memory creates resource and incident risk.",
    """PagedIterable<BlobItem> pages = container.listBlobs();
for (BlobItem item : pages) process(item);""",
    """retry exponential options
timeout and cancellation
LRO poll interval/deadline""",
    "Paged iterable follows continuation tokens; poller observes operation state while pipeline enforces retry policy.",
    "Interview answer: paging and long-running operation polling are separate resource-protocol concepts.",
)
add(
    "azure-sdk", "Testing", "Azurite, emulators and request pipeline tests",
    "Azure SDKs can be tested against local emulators or mocked HTTP/credential policies while retaining serialization and pipeline tests.",
    "Use Azurite/storage tests broadly and selected real-account data-plane tests for IAM/service semantics.",
    "Local emulator does not prove Managed Identity, Azure RBAC or every region/service limit.",
    """BlobClientBuilder endpoint = http://127.0.0.1:10000/devstoreaccount1
TokenCredential or connection string for local test only""",
    """unit: HTTP mock
integration: Azurite/emulator
contract: approved test subscription""",
    "Custom endpoint/credential/HTTP pipeline options preserve client mapping while replacing the transport target.",
    "Interview answer: emulator improves protocol feedback but does not validate identity/role or full cloud service behavior.",
)


add(
    "labs", "Spring Cloud Lab", "Lab: Spring Boot service with S3 or Blob Storage",
    "Build one REST service that uploads an order document to AWS S3 or Azure Blob using workload identity.",
    "Test local emulator, package container, configure cloud role and verify audit/retention.",
    "A local credentials file or broad cross-account storage role invalidates production trust.",
    """POST /documents -> save metadata -> upload object -> return stable document ID
Cloud variant: S3Template or BlobClient with managed credential""",
    """steps:
1. unit test
2. LocalStack/Azurite integration
3. container
4. deploy identity/role
5. verify access and deny wrong prefix/container""",
    "Interview answer: separate application behavior, object SDK/provider, identity policy, storage lifecycle and test endpoint.",
    ("Client", "Spring Boot", "Database Metadata", "Cloud Object Store"),
    (("Client", "Spring Boot", "upload"), ("Spring Boot", "Database Metadata", "record"), ("Spring Boot", "Cloud Object Store", "put object")),
    level="hands-on lab",
)
add(
    "labs", "Spring AI Lab", "Lab: RAG service with Spring AI and approved documents",
    "Build a Spring AI ChatClient with vector retrieval, sources, output validation and tool limits.",
    "Ingest approved docs with metadata/ACL, retrieve top relevant chunks and include source IDs in the answer.",
    "Unfiltered documents and unbounded tools can turn RAG into a prompt-injection and data-exfiltration path.",
    """ChatClient client = builder
    .defaultAdvisors(new QuestionAnswerAdvisor(vectorStore))
    .build();
Answer answer = client.prompt().user(question).call().entity(Answer.class);""",
    """index pipeline: parse/chunk/embed
retrieve: top-k + ACL
answer: sources + unknown handling""",
    "Interview answer: reliable RAG is an authorized retrieval/validation pipeline wrapped by a model call, not a larger prompt.",
    ("Documents", "Embedding Index", "Retriever", "Spring AI", "User"),
    (("Documents", "Embedding Index", "ingest"), ("User", "Retriever", "question"), ("Retriever", "Spring AI", "approved chunks"), ("Spring AI", "User", "grounded answer")),
    level="hands-on lab",
)
add(
    "labs", "Cloud Identity Lab", "Lab: replace cloud access keys with workload identity",
    "Run a Spring service first with environment credentials, then migrate to AWS role/STS or Azure Managed Identity/DefaultAzureCredential.",
    "Prove the selected principal and deny unrelated buckets/containers/queues.",
    "Copying temporary keys into local files/Pod secrets reintroduces long-lived secret handling.",
    """startup log: caller role/service principal
AWS: STS getCallerIdentity
Azure: DefaultAzureCredential + access token
negative test: unrelated resource denied""",
    """short-lived token
service data-role exact
no key/connection secret in image""",
    "Interview answer: workload identity shortens credential lifetime and ties permissions to the deployed workload.",
    level="hands-on lab",
)
add(
    "labs", "Full Stack Lab", "Lab: Spring Boot to Kubernetes, AWS and Azure",
    "Package one Spring Boot API, deploy it to Kubernetes and swap only the cloud data-plane integration for AWS or Azure.",
    "Prove the same application boundary works with S3/Blob, SQS/Service Bus and workload identity while keeping business code provider-neutral.",
    "Leaking provider SDK types throughout the service makes migration and test replacement expensive.",
    """interface DocumentStore { void put(String id, InputStream body); }
// Implement S3DocumentStore or AzureBlobDocumentStore.
// Bind one implementation by profile/condition.
""",
    """Docker image: immutable
Kubernetes deployment: probes + identity
Spring profile: aws or azure
integration tests: emulator + contract""",
    "The application depends on an internal port; a Spring configuration condition selects the cloud SDK adapter and IAM/Managed Identity.",
    "Interview angle: explain which layer stays portable and which adapter owns SDK credentials, retry and provider request shapes.",
    ("Spring API", "Internal Port", "AWS Adapter", "Azure Adapter", "Cloud Service"),
    (("Spring API", "Internal Port", "use"), ("Internal Port", "AWS Adapter", "aws profile"), ("Internal Port", "Azure Adapter", "azure profile"), ("AWS Adapter", "Cloud Service", "SDK call"), ("Azure Adapter", "Cloud Service", "SDK call")),
    level="hands-on lab",
)


INTERVIEW_QUESTIONS = (
    ("Why Spring", "Why choose Spring over plain Java?", "Spring supplies IoC, lifecycle, AOP, transaction, web, data and integration infrastructure while keeping business classes as POJOs.", "Saying Spring is only annotation syntax."),
    ("Internals", "How are beans created?", "Definitions are loaded, conditions/post-processors apply, the BeanFactory instantiates/wires/initializes/proxies, and destruction follows lifecycle.", "Talking only about @Autowired."),
    ("Boot", "What does auto-configuration do?", "It conditionally creates default beans from classpath/properties/existing definitions and backs off when the application supplies intent.", "Claiming Boot scans and creates everything unconditionally."),
    ("AOP", "Why can self-invocation bypass @Transactional?", "Many Spring features run through a proxy; a call on this directly targets the bean and bypasses the proxy advice.", "Assuming annotations are compiled into the method body."),
    ("Data", "How does Spring manage transactions?", "A transaction interceptor gets the PlatformTransactionManager and begins/joins/commits/rolls back around a bean method boundary.", "Ignoring propagation, checked exception rules and thread boundaries."),
    ("Web", "What does DispatcherServlet do?", "It is the front controller that maps requests, resolves arguments, invokes handlers, converts responses and applies framework advice.", "Saying controllers are selected by the server directly without adapters."),
    ("Security", "Why method security if routes are protected?", "The same service/domain operation can be invoked outside HTTP, so method-level authorization protects the business operation at every entry.", "Relying only on route matches."),
    ("AWS SDK", "How are credentials selected in AWS SDK v2?", "DefaultCredentialsProvider resolves an ordered identity chain and refreshes credentials; production should use workload role/identity and verify caller ARN.", "Hardcoding keys or assuming local developer credentials are the production role."),
    ("Azure SDK", "How does DefaultAzureCredential differ from an Azure role?", "DefaultAzureCredential authenticates and obtains a token; RBAC data-plane role/permissions determine what the token may access.", "Confusing successful login with authorization."),
    ("Spring AI", "How do you build reliable RAG in Spring AI?", "Use approved versioned ingestion, ACL-aware retrieval, bounded context/advisors, structured output validation, source reporting and evaluation.", "Treating vector similarity and model confidence as evidence."),
)


def add_interview(
    group: str,
    title: str,
    question: str,
    answer: str,
    pitfall: str,
) -> None:
    add(
        "interview",
        group,
        title,
        question,
        "Study how this Spring/cloud concept affects correctness, safety and operations.",
        answer,
        pitfall,
        f"""Question:
{question}

Strong answer:
{answer}

Follow-up:
Where does this behavior run: before bean creation, through a proxy, in the request thread, or in cloud infrastructure?""",
        f"""Practice prompt:
{question}

Expected outline:
1. define responsibility
2. explain internals
3. show Java/Spring example
4. state failure and operations concerns""",
        "Framework and runtime behavior must be combined with code, infrastructure and test evidence.",
        f"Interview answer: {answer}",
        ("Candidate", "Spring Component", "Runtime/Cloud", "Reviewer"),
        (("Candidate", "Spring Component", "explains"), ("Spring Component", "Runtime/Cloud", "runs"), ("Runtime/Cloud", "Reviewer", "observable behavior")),
        level="interview",
    )


for group, question, answer, pitfall in INTERVIEW_QUESTIONS:
    add_interview(group, question, question, answer, pitfall)


class SpringCatalog:
    def __init__(self) -> None:
        self.all_topics = tuple(TOPICS)
        self.by_id = {(topic.track, topic.id): topic for topic in self.all_topics}
        if len(self.by_id) != len(self.all_topics):
            raise ValueError("Topic IDs must be unique within each track.")

    def tracks(self) -> list[str]:
        return list(TRACKS)

    def track(self, name: str) -> dict[str, str]:
        return TRACKS[name]

    def groups(self, track: str) -> list[str]:
        groups: list[str] = []
        for topic in self.topics(track):
            if topic.group not in groups:
                groups.append(topic.group)
        return groups

    def topics(self, track: str, group: str | None = None) -> list[Topic]:
        return [
            topic
            for topic in self.all_topics
            if topic.track == track and (group is None or topic.group == group)
        ]

    def get(self, track: str, identifier: str) -> Topic:
        return self.by_id[(track, identifier)]

    def search(self, query: str, track: str | None = None) -> list[Topic]:
        needle = query.casefold()
        tracks = [track] if track else self.tracks()
        return [
            topic
            for name in tracks
            for topic in self.topics(name)
            if needle
            in " ".join(
                (topic.title, topic.group, topic.concept, topic.why, topic.usage, topic.internals)
            ).casefold()
        ]
