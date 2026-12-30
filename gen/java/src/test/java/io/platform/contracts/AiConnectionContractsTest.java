package io.platform.contracts;

import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.databind.exc.UnrecognizedPropertyException;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import io.platform.contracts.agentrunner.AiConnection;
import io.platform.contracts.agentrunner.AiSignIn;
import io.platform.contracts.agentrunner.AiSignInCode;
import io.platform.contracts.agentrunner.AiSignInRequest;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.nio.file.DirectoryStream;
import java.nio.file.Files;
import java.nio.file.Path;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

/** AI connections and sign-ins (v0.107.0), read from the same examples as tests/validate_ai_connection.py. */
class AiConnectionContractsTest {

    private static final Path EXAMPLES = Path.of("..", "..", "tests", "fixtures", "ai-connection");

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
        assertValidExamplesUnchanged("connection", AiConnection.class);
        assertValidExamplesUnchanged("sign-in", AiSignIn.class);
        assertValidExamplesUnchanged("request", AiSignInRequest.class);
        assertValidExamplesUnchanged("code", AiSignInCode.class);
    }
}
