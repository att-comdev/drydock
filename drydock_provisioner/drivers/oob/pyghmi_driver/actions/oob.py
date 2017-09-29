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
"""Driver for controlling OOB interface via IPMI.

Based on Openstack Ironic Pyghmi driver.
"""

import time
import logging

from oslo_config import cfg

from pyghmi.ipmi.command import Command
from pyghmi.exceptions import IpmiException

from drydock_provisioner.orchestrator.actions.orchestrator import BaseAction

import drydock_provisioner.error as errors

import drydock_provisioner.objects.fields as hd_fields
import drydock_provisioner.objects.task as task_model

import drydock_provisioner.drivers.oob.driver as oob_driver
import drydock_provisioner.drivers.driver as generic_driver

class PyghmiBaseAction(BaseAction):
    """Base action for Pyghmi executed actions."""

    def get_ipmi_session(self, node):
        """Initialize a Pyghmi IPMI session to the node.

        :param node: instance of objects.BaremetalNode
        :return: An instance of pyghmi.ipmi.command.Command initialized to nodes' IPMI interface
        """
        if node.oob_type != 'ipmi':
            raise errors.DriverError("Node OOB type is not IPMI")

        ipmi_network = self.node.oob_parameters['network']
        ipmi_address = self.node.get_network_address(ipmi_network)

        if ipmi_address is None:
            raise errors.DriverError("Node %s has no IPMI address" %
                                     (node.name))

        ipmi_account = self.node.oob_parameters['account']
        ipmi_credential = self.node.oob_parameters['credential']

        self.logger.debug("Starting IPMI session to %s with %s/%s" % (ipmi_address, ipmi_account, ipmi_credential[:1]))
        ipmi_session = Command(
            bmc=ipmi_address, userid=ipmi_account, password=ipmi_credential)

        return ipmi_session

     def exec_ipmi_command(self, node, func, *args):
        """Call an IPMI command after establishing a session.

        :param node: Instance of objects.BaremetalNode to execute against
        :param func: The pyghmi Command method to call
        :param args: The args to pass the func
        """
        attempts = 0
        while attempts < 5:
            try:
                self.logger.debug("Initializing IPMI session")
                ipmi_session = self.get_ipmi_session(node)
            except (IpmiException, errors.DriverError) as iex:
                self.logger.error("Error initializing IPMI session for node %s" % self.node.name)
                self.logger.debug("IPMI Exception: %s" % str(iex))
                self.logger.warning("IPMI command failed, retrying after 15 seconds...")
                time.sleep(15)
                attempts = attempts + 1
                continue

            try:
                self.logger.debug("Calling IPMI command %s on %s" % (func.__name__, self.node.name))
                response = func(ipmi_session, *args)
                ipmi_session.ipmi_session.logout()
                return response
            except IpmiException as iex:
                self.logger.error("Error sending command: %s" % str(iex))
                self.logger.warning("IPMI command failed, retrying after 15 seconds...")
                time.sleep(15)
                attempts = attempts + 1

class ValidationOobServices(PyghmiBaseAction):
    """Action to validation OOB services are available."""

    def start(self):
        self.task.add_status_msg(msg="OOB does not require services.", error=False, ctx='NA', ctx_type='NA')
        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.success()
        self.task.save()

        return


    def execute_task(self):
        task_action = self.task.action

        if len(self.task.node_list) != 1:
            self.orchestrator.task_field_update(
                self.task.get_id(),
                result=hd_fields.ActionResult.Incomplete,
                status=hd_fields.TaskStatus.Errored)
            raise errors.DriverError(
                "Multiple names (%s) in task %s node_list" %
                (len(self.task.node_list), self.task.get_id()))

        target_node_name = self.task.node_list[0]

        if self.node.get_name() != target_node_name:
            self.orchestrator.task_field_update(
                self.task.get_id(),
                result=hd_fields.ActionResult.Incomplete,
                status=hd_fields.TaskStatus.Errored)
            raise errors.DriverError("Runner node does not match "
                                     "task node scope")

        self.orchestrator.task_field_update(
            self.task.get_id(), status=hd_fields.TaskStatus.Running)

class ConfigNodePxe(PyghmiBaseAction):
    """Action to configure PXE booting via OOB."""

    def start(self):
        design_status, site_design = self.orchestrator.get_effective_site(self.task.design_ref)
        node_list = self.orchestrator.process_node_filter(self.task.node_filter, site_design)

        for n in node_list:
            self.task.add_status_msg(msg="Pyghmi doesn't configure PXE options.", error=True, ctx=n.name, ctx_type='node')
        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.failure()
        self.task.save()
        return

class SetNodeBoot(PyghmiBaseAction):
    """Action to configure a node to PXE boot."""

    def start(self):
        design_status, site_design = self.orchestrator.get_effective_site(self.task.design_ref)
        node_list = self.orchestrator.process_node_filter(self.task.node_filter, site_design)

        for n in node_list:
            self.logger.debug("Setting bootdev to PXE for %s" % n.name)
            self.task.add_status_msg(msg="Setting node to PXE boot.", error=False, ctx=n.name, ctx_type='node')
            self.exec_ipmi_command(n, Command.set_bootdev, 'pxe')

            time.sleep(3)

            bootdev = self.exec_ipmi_command(n, Command.get_bootdev)

            if bootdev is not None and (bootdev.get('bootdev', '') == 'network'):
                self.task.add_status_msg(msg="Set bootdev to PXE.", error=False, ctx=n.name, ctx_type='node')
                self.logger.debug("%s reports bootdev of network" % n.name)
                self.task.success()
            else:
                self.task.add_status_msg(msg="Unable to set bootdev to PXE.", error=True, ctx=n.name, ctx_type='node')
                self.task.failure()
                self.logger.warning("Unable to set node %s to PXE boot." % (n.name))

        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.save()
        return


class PowerOffNode(PyghmiBaseAction):
            worked = False

            self.logger.debug(
                "Sending set_power = off command to %s" % self.node.name)
            self.exec_ipmi_command(Command.set_power, 'off')

            i = 18

            while i > 0:
                self.logger.debug("Polling powerstate waiting for success.")
                power_state = self.exec_ipmi_command(Command.get_power)
                if power_state.get('powerstate', '') == 'off':
                    self.logger.debug("Node reports powerstate of off")
                    worked = True
                    break
                time.sleep(10)
                i = i - 1

            if worked:
                self.orchestrator.task_field_update(
                    self.task.get_id(),
                    result=hd_fields.ActionResult.Success,
                    status=hd_fields.TaskStatus.Complete)
            else:
                self.logger.error(
                    "Giving up on IPMI command to %s" % self.node.name)
                self.orchestrator.task_field_update(
                    self.task.get_id(),
                    result=hd_fields.ActionResult.Failure,
                    status=hd_fields.TaskStatus.Complete)
            return


class PowerOnNode(PyghmiBaseAction):
            worked = False

            self.logger.debug(
                "Sending set_power = off command to %s" % self.node.name)
            self.exec_ipmi_command(Command.set_power, 'off')

            i = 18

            while i > 0:
                self.logger.debug("Polling powerstate waiting for success.")
                power_state = self.exec_ipmi_command(Command.get_power)
                if power_state.get('powerstate', '') == 'off':
                    self.logger.debug("Node reports powerstate of off")
                    worked = True
                    break
                time.sleep(10)
                i = i - 1

            if worked:
                self.orchestrator.task_field_update(
                    self.task.get_id(),
                    result=hd_fields.ActionResult.Success,
                    status=hd_fields.TaskStatus.Complete)
            else:
                self.logger.error(
                    "Giving up on IPMI command to %s" % self.node.name)
                self.orchestrator.task_field_update(
                    self.task.get_id(),
                    result=hd_fields.ActionResult.Failure,
                    status=hd_fields.TaskStatus.Complete)
            return

class PowerCycleNode(PyghmiBaseAction):
            self.logger.debug(
                "Sending set_power = off command to %s" % self.node.name)
            self.exec_ipmi_command(Command.set_power, 'off')

            # Wait for power state of off before booting back up
            # We'll wait for up to 3 minutes to power off
            i = 18

            while i > 0:
                power_state = self.exec_ipmi_command(Command.get_power)
                if power_state is not None and power_state.get(
                        'powerstate', '') == 'off':
                    self.logger.debug(
                        "%s reports powerstate of off" % self.node.name)
                    break
                elif power_state is None:
                    self.logger.debug("None response on IPMI power query to %s"
                                      % self.node.name)
                time.sleep(10)
                i = i - 1

            if power_state.get('powerstate', '') == 'on':
                self.logger.warning(
                    "Failed powering down node %s during power cycle task" %
                    self.node.name)
                self.orchestrator.task_field_update(
                    self.task.get_id(),
                    result=hd_fields.ActionResult.Failure,
                    status=hd_fields.TaskStatus.Complete)
                return

            self.logger.debug(
                "Sending set_power = on command to %s" % self.node.name)
            self.exec_ipmi_command(Command.set_power, 'on')

            i = 18

            while i > 0:
                power_state = self.exec_ipmi_command(Command.get_power)
                if power_state is not None and power_state.get(
                        'powerstate', '') == 'on':
                    self.logger.debug(
                        "%s reports powerstate of on" % self.node.name)
                    break
                elif power_state is None:
                    self.logger.debug("None response on IPMI power query to %s"
                                      % self.node.name)
                time.sleep(10)
                i = i - 1

            if power_state.get('powerstate', '') == 'on':
                self.orchestrator.task_field_update(
                    self.task.get_id(),
                    result=hd_fields.ActionResult.Success,
                    status=hd_fields.TaskStatus.Complete)
            else:
                self.logger.warning(
                    "Failed powering up node %s during power cycle task" %
                    self.node.name)
                self.orchestrator.task_field_update(
                    self.task.get_id(),
                    result=hd_fields.ActionResult.Failure,
                    status=hd_fields.TaskStatus.Complete)
            return

class InterrogateOob(PyghmiBaseAction):
            mci_id = self.exec_ipmi_command(Command.get_mci)

            self.orchestrator.task_field_update(
                self.task.get_id(),
                result=hd_fields.ActionResult.Success,
                status=hd_fields.TaskStatus.Complete,
                result_detail=mci_id)
            return
