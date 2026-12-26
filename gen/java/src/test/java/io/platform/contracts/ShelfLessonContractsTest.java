package io.platform.contracts;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.exc.UnrecognizedPropertyException;
import com.fasterxml.jackson.databind.node.ObjectNode;
import io.platform.contracts.conventions.ConventionsShelfLesson;
import java.io.IOException;
import java.nio.file.DirectoryStream;
import java.nio.file.Files;
import java.nio.file.Path;
import org.junit.jupiter.api.Test;

/** The shared shelf (v0.100.0): the check of {@code conventions} is Java and reads a lesson as this class. */
class ShelfLessonContractsTest {

    private static final Path EXAMPLES = Path.of("..", "..", "tests", "fixtures", "shelf-lesson");

    private final ObjectMapper mapper = new ObjectMapper();

    private JsonNode example(String name) throws IOException {
        return mapper.readTree(EXAMPLES.resolve(name).toFile());
    }

    @Test
    void everyValidExampleComesBackUnchanged() throws IOException {
        int read = 0;
        try (DirectoryStream<Path> files = Files.newDirectoryStream(EXAMPLES, "valid-*.json")) {
            for (Path file : files) {
                JsonNode doc = mapper.readTree(file.toFile());
                JsonNode back = mapper.valueToTree(mapper.treeToValue(doc, ConventionsShelfLesson.class));
                assertEquals(doc, back, file.getFileName().toString());
                read++;
            }
        }
        assertTrue(read > 0, "no example was read");
    }

    @Test
    void aClientsLessonKeepsWhereItWasLearnedAndWhoRewroteIt() throws IOException {
        ConventionsShelfLesson lesson =
                mapper.treeToValue(example("valid-accepted-from-a-client-rewritten.json"), ConventionsShelfLesson.class);

        assertEquals(ConventionsShelfLesson.Status.ACCEPTED, lesson.getStatus());
        assertEquals("owner", lesson.getAccepted().getBy());
        assertEquals("architect", lesson.getRewritten().getBy());
        assertEquals(Boolean.TRUE, lesson.getLearnedIn().get(0).getClientApp());
        assertNull(lesson.getCopies().get(0).getRetiredOn());
        assertEquals("2026-12-26", lesson.getCopies().get(1).getRetiredOn());
    }

    @Test
    void whatDoesNotApplyIsLeftOutAndNotWrittenAsNull() throws IOException {
        ConventionsShelfLesson lesson = mapper.treeToValue(example("valid-proposed.json"), ConventionsShelfLesson.class);
        JsonNode written = mapper.valueToTree(lesson);

        assertNull(lesson.getAccepted());
        assertFalse(written.has("accepted"));
        assertFalse(written.has("declined"));
        assertFalse(written.has("rewritten"));
        assertFalse(written.get("learnedIn").get(1).has("note"));
    }

    @Test
    void anUnknownMemberIsRefused() throws IOException {
        ObjectNode doc = (ObjectNode) example("valid-proposed.json");
        doc.put("origin", "shelf-own");

        assertThrows(UnrecognizedPropertyException.class, () -> mapper.treeToValue(doc, ConventionsShelfLesson.class));
    }
}
