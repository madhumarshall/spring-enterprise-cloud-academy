from pathlib import Path
from latest_updates import UpdateChecker

SOURCES = (
    {"id":"spring-boot","title":"Spring Boot project and releases","url":"https://spring.io/projects/spring-boot","why":"Supported Boot lines, Java baselines and managed dependencies govern application upgrades.","learnNext":"Select the supported Boot line, read migration notes and regenerate a dependency baseline.","bundledAt":"2026-12-08"},
    {"id":"spring-framework","title":"Spring Framework reference","url":"https://docs.spring.io/spring-framework/reference/","why":"Core container, web, AOP, validation and reactive behavior changes can affect runtime assumptions.","learnNext":"Review what's new and migration guidance for the next major/minor framework line.","bundledAt":"2026-12-08"},
    {"id":"spring-security","title":"Spring Security project and releases","url":"https://spring.io/projects/spring-security","why":"Security filter, OAuth, password and authorization changes require explicit verification.","learnNext":"Test authentication and authorization flows after reading the official migration notes.","bundledAt":"2026-12-08"},
    {"id":"spring-data","title":"Spring Data project","url":"https://spring.io/projects/spring-data","why":"Repository, query, mapping and driver compatibility influence persistence upgrades.","learnNext":"Match your datastore driver and Spring Data release train before changing dependencies.","bundledAt":"2026-12-08"},
    {"id":"spring-cloud","title":"Spring Cloud project and release trains","url":"https://spring.io/projects/spring-cloud","why":"Release-train alignment and support windows affect Boot, gateway, config and resilience components.","learnNext":"Confirm the Cloud release train and individual project compatibility with Boot.","bundledAt":"2026-12-08"},
    {"id":"spring-ai","title":"Spring AI reference","url":"https://docs.spring.io/spring-ai/reference/","why":"Model clients, vector stores, advisors and tool APIs evolve rapidly.","learnNext":"Review current ChatClient, tool and retrieval contracts, then pin and test the model integration.","bundledAt":"2026-12-08"},
)

def update_checker(root: Path) -> UpdateChecker:
    return UpdateChecker(SOURCES, root / ".data" / "latest-updates.json", user_agent="spring-academy/latest-updates")