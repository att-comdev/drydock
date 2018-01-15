# Copyright 2017 AT&T Intellectual Property.  All other rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Shared fixtures used by integration tests."""
from unittest.mock import MagicMock

import drydock_provisioner.objects as objects

from drydock_provisioner.orchestrator.orchestrator import Orchestrator

import pytest


@pytest.fixture()
def deckhand_orchestrator_mock(drydock_state_mock, deckhand_ingester):
    orchestrator = Orchestrator(
        state_manager=drydock_state_mock, ingester=deckhand_ingester)
    return orchestrator


@pytest.fixture()
def drydock_state_mock(drydock_state_setup):
    build_data = objects.BuildData(
        node_name="test",
        task_id="tid",
        generator="lshw",
        data_format="text/plain",
        data_element="<mocktest></mocktest>")
    drydock_state_setup.get_build_data = MagicMock(return_value=[build_data])

    return drydock_state_setup
