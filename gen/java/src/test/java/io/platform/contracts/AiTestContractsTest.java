package io.platform.contracts;

import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.databind.exc.UnrecognizedPropertyException;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import io.platform.contracts.agentrunner.AiTest;
import io.platform.contracts.agentrunner.AiTestRequest;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.nio.file.DirectoryStream;
import java.nio.file.Files;
import java.nio.file.Path;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

/** Tests of a provider and model (v0.108.0), read from the same examples as tests/validate_ai_test.py. */
class AiTestContractsTest {

    private static final Path EXAMPLES = Path.of("..", "..", "tests", "fixtures", "ai-test");

    private final ObjectMapper mapper = new ObjectMapper()
            .registerModule(new JavaTimeModule())
            .disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS)
            .disable(DeserializationFeature.ADJUST_DATES_TO_CONTEXT_TIME_ZONE);

    private void assertValidExamplesUnchanged(String shape, Class<?> type) throws IOException {
        int read = 0;
        try (DirectoryStream<Path> files = Files.newDirectoryStream(EXAMPLES.resolve(shape), "valid-*.json")) {
            for (Path file : files) {
                Object value = mapper.readValue(file.toFile(), type);
                assertEquals(mapper.readTree(file.toFile()),
                        mapper.readTree(mapper.writeValueAsString(value)), file.toString());
                read++;
            }
        }
        assertTrue(read > 0, shape);
        assertThrows(UnrecognizedPropertyException.class, () -> mapper.readValue(
                EXAMPLES.resolve(shape).resolve("invalid-root-extra-key.json").toFile(), type));
    }

    @Test
    void theValidExamplesRoundTripWithTheirNulls() throws IOException {
        assertValidExamplesUnchanged("test", AiTest.class);
        assertValidExamplesUnchanged("request", AiTestRequest.class);
    }
}
