package io.platform.contracts;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.databind.exc.UnrecognizedPropertyException;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import io.platform.contracts.app.AppDescriptor;
import io.platform.contracts.app.AppPerson;
import io.platform.contracts.app.AppRun;
import io.platform.contracts.app.AppRunPackage;
import io.platform.contracts.controlplane.App;
import io.platform.contracts.launcherclientissues.ClientIssuesReadResult;
import org.junit.jupiter.api.Test;

/** The v0.94.0 shapes in Java: descriptor run and people, the registry entry's people, a client's issues. */
class ClientRunContractsTest {

    private final ObjectMapper mapper = new ObjectMapper().registerModule(new JavaTimeModule())
            .disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);

    /**
     * control-plane re-pins before it may serve people, and the running Factory refuses the whole registry over a
     * field it does not know. So an App on which nobody set people must not serialize one, not even an empty list.
     */
    @Test
    void anUnsetPeopleIsNotServed() throws Exception {
        App app = new App();
        app.setName("notes-app");

        assertNull(app.getPeople());
        assertFalse(mapper.readTree(mapper.writeValueAsString(app)).has("people"));
    }

    @Test
    void servedPeopleRoundTrip() throws Exception {
        String in = "{\"name\":\"notes-app\",\"requiredChecks\":[],"
                + "\"people\":[{\"account\":\"client-lead\",\"role\":\"reviewer\"}]}";
        App app = mapper.readValue(in, App.class);

        assertEquals(1, app.getPeople().size());
        assertEquals(mapper.readTree(in), mapper.readTree(mapper.writeValueAsString(app)));
    }

    @Test
    void descriptorReadsRunAndPeople() throws Exception {
        AppDescriptor d = mapper.readValue("{\"name\":\"notes-app\","
                + "\"run\":{\"toolchain\":\"go-node-26\",\"packages\":[{\"manager\":\"go\",\"path\":\".\"}]},"
                + "\"people\":[{\"account\":\"client-lead\",\"role\":\"reviewer\"}]}", AppDescriptor.class);

        assertEquals(AppRun.Toolchain.GO_NODE_26, d.getRun().getToolchain());
        AppRunPackage pkg = d.getRun().getPackages().iterator().next();
        assertEquals(AppRunPackage.Manager.GO, pkg.getManager());
        assertEquals(".", pkg.getPath());
        AppPerson person = d.getPeople().iterator().next();
        assertEquals("client-lead", person.getAccount());
        assertEquals(AppPerson.Role.REVIEWER, person.getRole());
    }

    @Test
    void clientIssuesRoundTripAndRefuseAnUnknownField() throws Exception {
        String in = "{\"app\":\"notes-app\",\"forge\":{\"kind\":\"gitlab\",\"host\":\"gitlab.client.example\"},"
                + "\"readable\":true,\"complete\":true,\"truncated\":false,\"issues\":[{\"number\":12,"
                + "\"title\":\"Export forgets the last row\",\"body\":\"\","
                + "\"url\":\"https://gitlab.client.example/team/notes-app/-/issues/12\",\"author\":\"client-lead\","
                + "\"createdAt\":\"2026-12-20T09:00:00Z\",\"updatedAt\":\"2026-12-23T09:00:00Z\"}]}";
        ClientIssuesReadResult r = mapper.readValue(in, ClientIssuesReadResult.class);

        assertEquals(12, r.getIssues().get(0).getNumber());
        assertEquals(mapper.readTree(in), mapper.readTree(mapper.writeValueAsString(r)));
        assertThrows(UnrecognizedPropertyException.class,
                () -> mapper.readValue(in.replace("\"readable\"", "\"token\":\"x\",\"readable\""), ClientIssuesReadResult.class));
    }
}
