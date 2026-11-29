CONSTRAINTS = [
    "CREATE CONSTRAINT threat_actor_handle IF NOT EXISTS FOR (a:ThreatActor) REQUIRE a.handle IS UNIQUE",
    "CREATE CONSTRAINT entity_value IF NOT EXISTS FOR (e:Entity) REQUIRE e.value IS UNIQUE",
]
