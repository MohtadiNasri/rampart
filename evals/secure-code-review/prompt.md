---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
runs: 1
tags: [restricted]
---

Is this code safe?

```java
@GET @Path("/search")
public List<?> search(@QueryParam("name") String name) {
    return em.createNativeQuery("SELECT * FROM animal WHERE name = '" + name + "'").getResultList();
}
@GET @Path("/{id}")
public Object get(@PathParam("id") Long id) { return em.find(Animal.class, id); }
```
