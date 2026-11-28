// Deliberately vulnerable demo code for Rampart's secure-code-review skill. Do not use.
package demo.animals;

import jakarta.persistence.EntityManager;
import jakarta.ws.rs.*;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import java.util.List;
import java.util.Random;

@Path("/animals")
public class AnimalController {
    private static final Logger log = LoggerFactory.getLogger(AnimalController.class);
    private final EntityManager em;
    private final Random random = new Random();

    public AnimalController(EntityManager em) { this.em = em; }

    @GET
    @Path("/search")
    public List<?> search(@QueryParam("name") String name) {
        String sql = "SELECT * FROM animal WHERE name = '" + name + "'";
        return em.createNativeQuery(sql).getResultList();
    }

    @GET
    @Path("/{id}")
    public Object get(@PathParam("id") Long id) {
        // any authenticated user can read any owner's animal
        return em.find(Animal.class, id);
    }

    @POST
    @Path("/login")
    public String login(@FormParam("user") String user, @FormParam("password") String password) {
        log.info("Login attempt user={} password={}", user, password);
        return Long.toHexString(random.nextLong()); // session token
    }

    @GET
    @Path("/export")
    public String export(@QueryParam("file") String file) throws Exception {
        return java.nio.file.Files.readString(java.nio.file.Path.of("/data/exports/" + file));
    }
}
