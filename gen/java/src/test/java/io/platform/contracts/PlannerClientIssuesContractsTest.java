package io.platform.contracts;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.databind.exc.UnrecognizedPropertyException;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import io.platform.contracts.plannerclientissues.PlannerClientIssuesCheck;
import io.platform.contracts.plannerclientissues.PlannerClientIssuesPass;
import io.platform.contracts.plannerclientissues.PlannerClientIssuesSetting;
import io.platform.contracts.plannerclientissues.PlannerClientIssuesSettingRequest;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.OffsetDateTime;
import java.util.List;
import org.junit.jupiter.api.Test;

/** The planner's client-issues switch and its last pass (v0.96.0), read from the shared examples. */
class PlannerClientIssuesContractsTest {

    private static final Path EXAMPLES = Path.of("..", "..", "tests", "fixtures", "planner-client-issues");

    private final ObjectMapper mapper = new ObjectMapper().registerModule(new JavaTimeModule())
            .disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);

    private String example(String name) throws Exception {
        return Files.readString(EXAMPLES.resolve(name + ".json"));
    }

    @Test
    void readsASettingWithAndWithoutALastPass() throws Exception {
        PlannerClientIssuesSetting on = mapper.readValue(example("setting-on"), PlannerClientIssuesSetting.class);
        assertEquals("EZB", on.getProject());
        assertTrue(on.getEnabled());
        assertEquals("ok", on.getLastPass().getOutcome());
        assertEquals(List.of("EZB-41", "EZB-42"), on.getLastPass().getCreated());
        assertEquals(3, on.getLastPass().getWaiting());

        assertNull(mapper.readValue(example("setting-off-never-passed"), PlannerClientIssuesSetting.class).getLastPass());
    }

    @Test
    void readsAFailedPassAndAnOutcomeItDoesNotKnow() throws Exception {
        String in = example("pass-tracker-failed");
        PlannerClientIssuesPass pass = mapper.readValue(in, PlannerClientIssuesPass.class);
        assertEquals("YouTrack answered 503", pass.getReason());
        assertEquals(OffsetDateTime.parse("2026-12-24T18:15:00Z"), pass.getAt());
        assertEquals(mapper.readTree(in), mapper.readTree(mapper.writeValueAsString(pass)));

        assertEquals("tracker-paused",
                mapper.readValue(in.replace("tracker-failed", "tracker-paused"), PlannerClientIssuesPass.class).getOutcome());
    }

    @Test
    void aCheckOfAnAppThatIsOffHasNothingElse() throws Exception {
        String in = example("check-off");
        PlannerClientIssuesCheck off = mapper.readValue(in, PlannerClientIssuesCheck.class);
        assertNull(off.getCreated());
        assertNull(off.getNoted());
        assertNull(off.getWaiting());
        assertEquals(mapper.readTree(in), mapper.readTree(mapper.writeValueAsString(off)));

        assertEquals(List.of("EZB-12: changed", "EZB-9: gone"),
                mapper.readValue(example("check-ok"), PlannerClientIssuesCheck.class).getNoted());
    }

    @Test
    void theRequestHoldsOnlyTheSwitch() throws Exception {
        assertEquals("{\"enabled\":false}", mapper.writeValueAsString(new PlannerClientIssuesSettingRequest(false)));
        assertThrows(UnrecognizedPropertyException.class,
                () -> mapper.readValue("{\"enabled\":true,\"project\":\"EZB\"}", PlannerClientIssuesSettingRequest.class));
    }
}
