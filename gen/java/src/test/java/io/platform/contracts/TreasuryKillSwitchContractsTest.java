package io.platform.contracts;

import com.fasterxml.jackson.databind.ObjectMapper;
import io.platform.contracts.treasury.TreasuryKillSwitchStatus;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

class TreasuryKillSwitchContractsTest {

    private final ObjectMapper mapper = new ObjectMapper();

    private TreasuryKillSwitchStatus read(String json) throws Exception {
        return mapper.readValue(json, TreasuryKillSwitchStatus.class);
    }

    @Test
    void readsTheAnswerTreasurySends() throws Exception {
        TreasuryKillSwitchStatus on = read("{\"data\":{\"active\":true,\"reason\":\"runaway\"},\"error\":null}");
        assertEquals(Boolean.TRUE, on.getData().getActive());
        assertEquals("runaway", on.getData().getReason());

        TreasuryKillSwitchStatus off = read("{\"data\":{\"active\":false,\"reason\":null},\"error\":null}");
        assertEquals(Boolean.FALSE, off.getData().getActive());
        assertNull(off.getData().getReason());
    }

    @Test
    void aMissingFlagIsNotReadAsOff() throws Exception {
        assertNull(read("{\"data\":{}}").getData().getActive());
    }

    @Test
    void aMemberAddedLaterIsNotRefused() throws Exception {
        TreasuryKillSwitchStatus answer = read("{\"data\":{\"active\":true,\"since\":\"x\"},\"trace\":\"y\"}");
        assertEquals(Boolean.TRUE, answer.getData().getActive());
    }
}
