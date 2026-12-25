package io.platform.contracts;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.exc.UnrecognizedPropertyException;
import io.platform.contracts.launcherreviewlogin.LauncherReviewLogin;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

class ReviewLoginContractsTest {

    private final ObjectMapper mapper = new ObjectMapper();

    @Test
    void roundTripsTheReviewLogin() throws Exception {
        String json = "{\"name\":\"demo@review.local\",\"password\":\"demo-only-not-real\"}";
        LauncherReviewLogin login = mapper.readValue(json, LauncherReviewLogin.class);
        assertEquals("demo@review.local", login.getName());
        assertEquals("demo-only-not-real", login.getPassword());
        assertEquals(mapper.readTree(json), mapper.readTree(mapper.writeValueAsString(login)));
    }

    @Test
    void rejectsAnUnknownProperty() {
        assertThrows(UnrecognizedPropertyException.class, () -> mapper.readValue(
                "{\"name\":\"demo@review.local\",\"password\":\"demo-only-not-real\",\"site\":\"x\"}",
                LauncherReviewLogin.class));
    }
}
