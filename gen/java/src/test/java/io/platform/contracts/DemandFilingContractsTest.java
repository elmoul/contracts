package io.platform.contracts;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.exc.UnrecognizedPropertyException;
import com.fasterxml.jackson.databind.exc.ValueInstantiationException;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import io.platform.contracts.agentrunner.RunnerDemandFilingRequest;
import io.platform.contracts.agentrunner.RunnerDemandFilingResult;
import io.platform.contracts.demandcoordinator.Demand;
import org.junit.jupiter.api.Test;

import java.nio.file.Path;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

/** Filing a demand without an agent (v0.104.0), read from the same examples as tests/validate_demand_filing.py. */
class DemandFilingContractsTest {

    private static final Path EXAMPLES = Path.of("..", "..", "tests", "fixtures", "demand-filing");

    private final ObjectMapper mapper = new ObjectMapper().registerModule(new JavaTimeModule());

    private <T> T read(String example, Class<T> type) throws Exception {
        return mapper.readValue(EXAMPLES.resolve(example).toFile(), type);
    }

    private void assertUnchanged(String example, Object value) throws Exception {
        assertEquals(mapper.readTree(EXAMPLES.resolve(example).toFile()),
                mapper.readTree(mapper.writeValueAsString(value)));
    }

    @Test
    void theRequestRoundTrips() throws Exception {
        String example = "request/valid-request.json";
        RunnerDemandFilingRequest request = read(example, RunnerDemandFilingRequest.class);
        assertEquals("conventions", request.getRepo());
        assertEquals("2026-12-28-contracts-filing-without-an-agent.md", request.getFile());
        assertUnchanged(example, request);
        assertThrows(UnrecognizedPropertyException.class,
                () -> read("request/invalid-extra-key.json", RunnerDemandFilingRequest.class));
    }

    @Test
    void theThreeAnswersRoundTripWithoutNulls() throws Exception {
        RunnerDemandFilingResult filed = read("result/valid-filed.json", RunnerDemandFilingResult.class);
        assertEquals(RunnerDemandFilingResult.Outcome.FILED, filed.getOutcome());
        assertNull(filed.getReason());
        assertUnchanged("result/valid-filed.json", filed);

        RunnerDemandFilingResult already = read("result/valid-already-filed.json", RunnerDemandFilingResult.class);
        assertNull(already.getCommit());
        assertUnchanged("result/valid-already-filed.json", already);

        String busy = "result/valid-refused-repository-busy.json";
        RunnerDemandFilingResult refused = read(busy, RunnerDemandFilingResult.class);
        assertEquals(RunnerDemandFilingResult.Reason.REPOSITORY_BUSY, refused.getReason());
        assertUnchanged(busy, refused);
    }

    @Test
    void aDemandMayAskForAnAgent() throws Exception {
        Demand asks = read("demand/valid-on-close-agent.json", Demand.class);
        assertEquals(Demand.OnClose.AGENT, asks.getOnClose());
        assertEquals("agent", mapper.readTree(mapper.writeValueAsString(asks)).get("on-close").asText());

        Demand plain = read("demand/valid-without-on-close.json", Demand.class);
        assertNull(plain.getOnClose());
        assertFalse(mapper.readTree(mapper.writeValueAsString(plain)).has("on-close"));

        assertThrows(ValueInstantiationException.class,
                () -> read("demand/invalid-on-close-a-note.json", Demand.class));
    }
}
