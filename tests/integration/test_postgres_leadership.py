import pytest

import logging
import uuid
import time

from oslo_config import cfg

import drydock_provisioner.objects as objects
import drydock_provisioner.config as config

from drydock_provisioner.statemgmt.state import DrydockState


class TestPostgres(object):
    def test_claim_leadership(self, blank_state):
        """Test that a node can claim leadership.

        First test claiming leadership with an empty table, simulating startup
        Second test that an immediate follow-up claim is denied
        Third test that a usurping claim after the grace period succeeds
        """
        ds = blank_state

        first_leader = uuid.uuid4()
        second_leader = uuid.uuid4()

        print("Claiming leadership for %s" % str(first_leader.bytes))
        crown = ds.claim_leadership(first_leader)

        assert crown == True

        print("Claiming leadership for %s" % str(second_leader.bytes))
        crown = ds.claim_leadership(second_leader)

        assert crown == False

        time.sleep(20)

        print(
            "Claiming leadership for %s after 20s" % str(second_leader.bytes))
        crown = ds.claim_leadership(second_leader)

        assert crown == True

