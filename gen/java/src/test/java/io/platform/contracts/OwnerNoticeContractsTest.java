package io.platform.contracts;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.exc.UnrecognizedPropertyException;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import io.platform.contracts.observe.OwnerNotice;
import org.junit.jupiter.api.Test;

/**
 * owner.notice/1 (v0.81.1): the demand-coordinator (Java) publishes its owner list in this shape.
 * The schema is closed, so an unknown property must be refused.
 */
class OwnerNoticeContractsTest {

    private final ObjectMapper mapper = new ObjectMapper().registerModule(new JavaTimeModule())
            .disable(com.fasterxml.jackson.databind.SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);

    private static String json(String severity, String state, String link) {
        return "{\"source\":\"demand-coordinator\",\"kind\":\"demand-waiting\","
                + "\"severity\":\"" + severity + "\",\"title\":\"A demand waits for you\","
                + "\"since\":\"2026-12-16T08:00:00Z\",\"link\":" + link + ","
                + "\"dedupeKey\":\"demand:abc\",\"state\":\"" + state + "\"}";
    }

    @Test
    void highOpenNoticeRoundTrips() throws Exception {
        String in = json("high", "open", "\"http://localhost:8082/board\"");
        OwnerNotice n = mapper.readValue(in, OwnerNotice.class);

        assertEquals("demand-coordinator", n.getSource());
        assertEquals(OwnerNotice.Severity.HIGH, n.getSeverity());
        assertEquals(OwnerNotice.State.OPEN, n.getState());
        assertEquals("http://localhost:8082/board", n.getLink().toString());
        assertEquals("demand:abc", n.getDedupeKey());
        assertEquals(mapper.readTree(in), roundTrip(n));
    }

    @Test
    void normalClosedNoticeWithNullLinkRoundTrips() throws Exception {
        OwnerNotice n = mapper.readValue(json("normal", "closed", "null"), OwnerNotice.class);

        assertEquals(OwnerNotice.Severity.NORMAL, n.getSeverity());
        assertEquals(OwnerNotice.State.CLOSED, n.getState());
        assertNull(n.getLink());
        assertEquals(OwnerNotice.State.CLOSED,
                mapper.readValue(mapper.writeValueAsString(n), OwnerNotice.class).getState());
    }

    @Test
    void unknownPropertyIsRefused() {
        String base = json("high", "open", "null");
        String in = base.substring(0, base.length() - 1) + ",\"extra\":1}";
        assertThrows(UnrecognizedPropertyException.class, () -> mapper.readValue(in, OwnerNotice.class));
    }

    private JsonNode roundTrip(OwnerNotice n) throws Exception {
        return mapper.readTree(mapper.writeValueAsString(n));
    }
}
