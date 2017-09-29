import pytest

import logging
import uuid
import time

from oslo_config import cfg

from sqlalchemy import sql
from sqlalchemy import create_engine

from drydock_provisioner import objects
import drydock_provisioner.config as config

from drydock_provisioner.control.base import DrydockRequestContext
from drydock_provisioner.statemgmt.state import DrydockState


class TestPostgres(object):
    def test_task_insert(self, blank_state):
        """Test that a task can be inserted into the database."""
        ctx = DrydockRequestContext()
        ctx.user = 'sh8121'
        ctx.external_marker = str(uuid.uuid4())

        task = objects.Task(
            action='deploy_node',
            design_ref='http://foo.bar/design',
            context=ctx)

        result = blank_state.post_task(task)

        assert result == True

    def test_subtask_append(self, blank_state):
        """Test that the atomic subtask append method works."""

        task = objects.Task(
            action='deploy_node', design_ref='http://foobar/design')
        subtask = objects.Task(
            action='deploy_node',
            design_ref='http://foobar/design',
            parent_task_id=task.task_id)

        blank_state.post_task(task)
        blank_state.post_task(subtask)
        blank_state.add_subtask(task.task_id, subtask.task_id)

        test_task = blank_state.get_task(task.task_id)

        assert subtask.task_id in test_task.subtask_id_list

    def test_task_select(self, populateddb, drydock_state):
        """Test that a task can be selected."""
        result = drydock_state.get_task(populateddb.task_id)

        assert result is not None
        assert result.design_ref == populateddb.design_ref

    def test_task_list(self, populateddb, drydock_state):
        """Test getting a list of all tasks."""

        result = drydock_state.get_tasks()

        assert len(result) == 1

    @pytest.fixture(scope='function')
    def populateddb(self, blank_state):
        """Add dummy task to test against."""
        task = objects.Task(
            action='prepare_site', design_ref='http://test.com/design')

        blank_state.post_task(task)

        return task
