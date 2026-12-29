package io.platform.contracts;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.databind.exc.UnrecognizedPropertyException;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import io.platform.contracts.events.UsageEvent;
import org.junit.jupiter.api.Test;

import java.nio.file.Path;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

/** The run and the cache tokens of a usage event (v0.105.0), read from the same examples as tests/validate_usage_event.py. */
class UsageEventContractsTest {

    private static final Path EXAMPLES = Path.of("..", "..", "tests", "fixtures", "usage-event");

    private final ObjectMapper mapper = new ObjectMapper().registerModule(new JavaTimeModule())
            .disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);

    private UsageEvent read(String example) throws Exception {
        return mapper.readValue(EXAMPLES.resolve(example).toFile(), UsageEvent.class);
    }

    private JsonNode written(UsageEvent event) throws Exception {
        return mapper.readTree(mapper.writeValueAsString(event));
    }

    @Test
    void anEventOfAnAgentRunRoundTrips() throws Exception {
        String example = "valid-with-run-and-cache.json";
        UsageEvent event = read(example);
        assertEquals("0b8f6c1e-52a7-4d0e-9a55-6f1f3f0c2d11", event.getRunId());
        assertEquals(493143, event.getCacheWriteTokens());
        assertEquals(13985314, event.getCacheReadTokens());
        assertEquals(mapper.readTree(EXAMPLES.resolve(example).toFile()), written(event));
    }

    /** A producer that only re-pins must not start to send the new names: a strict reader on an older pin refuses them. */
    @Test
    void anUnsetFieldIsNotWritten() throws Exception {
        UsageEvent event = read("valid-without-run-and-cache.json");
        assertNull(event.getRunId());
        assertNull(event.getCacheWriteTokens());
        assertNull(event.getCacheReadTokens());
        JsonNode json = written(event);
        assertFalse(json.has("runId"));
        assertFalse(json.has("cacheWriteTokens"));
        assertFalse(json.has("cacheReadTokens"));
        assertEquals(9, json.size());
    }

    @Test
    void anUnknownFieldIsRefusedByAStrictMapper() {
        assertThrows(UnrecognizedPropertyException.class, () -> read("invalid-unknown-field.json"));
    }
}
