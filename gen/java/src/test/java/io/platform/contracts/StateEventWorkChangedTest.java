package io.platform.contracts;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import com.fasterxml.jackson.databind.JsonMappingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import io.platform.contracts.events.WorkChangedEvent;
import io.platform.contracts.events.WorkChangedPayload;
import java.nio.file.Files;
import java.nio.file.Path;
import org.junit.jupiter.api.Test;

/** v0.106.0 adds work.changed: the Java wrapper reads the same fixtures as the schema test. */
class StateEventWorkChangedTest {

    private final ObjectMapper mapper = new ObjectMapper().registerModule(new JavaTimeModule());

    private static String fixture(String kind) throws Exception {
        return Files.readString(Path.of("../../tests/fixtures/state-event/work-changed-" + kind + ".json"));
    }

    @Test
    void everyKindReadsAndWritesBackTheSamePayload() throws Exception {
        for (String kind : new String[] {"demand", "task", "rebuild", "app-deleting", "app-deleted", "app-delete-failed"}) {
            WorkChangedEvent event = mapper.readValue(fixture(kind), WorkChangedEvent.class);

            assertEquals(WorkChangedEvent.TypeEnum.WORK_CHANGED, event.getType());
            assertEquals(WorkChangedPayload.KindEnum.fromValue(kind.split("-")[0]), event.getPayload().getKind());
            assertEquals(
                    mapper.readTree(fixture(kind)).get("payload"),
                    mapper.readTree(mapper.writeValueAsString(event.getPayload())));
        }
    }

    @Test
    void unknownAttentionAndUnknownFieldAreRefused() throws Exception {
        String task = fixture("task");

        assertThrows(JsonMappingException.class, () -> mapper.readValue(
                task.replace("\"owner\"", "\"urgent\""), WorkChangedEvent.class));
        assertThrows(JsonMappingException.class, () -> mapper.readValue(
                task.replace("\"kind\"", "\"note\": \"x\", \"kind\""), WorkChangedEvent.class));
    }
}
