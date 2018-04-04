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
"""Driver for controlling OOB interface via libvirt api."""

import time
import libvirt
from urllib.parse import urlparse

from drydock_provisioner.orchestrator.actions.orchestrator import BaseAction

import drydock_provisioner.error as errors

import drydock_provisioner.objects.fields as hd_fields


class LibvirtBaseAction(BaseAction):
    """Base action for Pyghmi executed actions."""

    def get_libvirt_session(self, node):
        """Initialize a Libvirt session to the node hypervisor.

        :param node: instance of objects.BaremetalNode
        :return: An instance of libvirt session
        """
        if node.oob_type != 'virsh':
            raise errors.DriverError("Node OOB type is not virsh")

        virsh_url = node.oob_parameters.get('network', None)

        if not virsh_url:
            raise errors.DriverError("Node %s has no virsh URL defined" %
                                     (node.name))

        url_parts = urlparse(virsh_url)

        if url_parts.scheme != "qemu+ssh":
            raise errors.DriverError("Node %s has invalid virsh URL scheme %s. "
                                     "Only 'qemu+ssh' supported." % (node.name, url_parts.scheme))

        self.logger.debug("Starting virsh session to hypervisor %s " %
                          (virsh_url))
        virsh_ses = libvirt.open(virsh_url)

        if not virsh_ses:
            raise errors.DriverError("Unable to establish libvirt session to %s." % virsh_url)

        return virsh_ses


class ValidateOobServices(LibvirtBaseAction):
    """Action to validation OOB services are available."""

    def start(self):
        self.task.add_status_msg(
            msg="OOB does not require services.",
            error=False,
            ctx='NA',
            ctx_type='NA')
        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.success()
        self.task.save()

        return


class ConfigNodePxe(LibvirtBaseAction):
    """Action to configure PXE booting via OOB."""

    def start(self):
        self.task.set_status(hd_fields.TaskStatus.Running)
        self.task.save()

        design_status, site_design = self.orchestrator.get_effective_site(
            self.task.design_ref)
        node_list = self.orchestrator.process_node_filter(
            self.task.node_filter, site_design)

        for n in node_list:
            self.task.add_status_msg(
                msg="Libvirt doesn't configure PXE options.",
                error=True,
                ctx=n.name,
                ctx_type='node')
        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.failure()
        self.task.save()
        return


class SetNodeBoot(PyghmiBaseAction):
    """Action to configure a node to PXE boot."""

    def start(self):
        self.task.set_status(hd_fields.TaskStatus.Running)
        self.task.save()

        design_status, site_design = self.orchestrator.get_effective_site(
            self.task.design_ref)
        node_list = self.orchestrator.process_node_filter(
            self.task.node_filter, site_design)

        for n in node_list:
            self.logger.debug("Setting bootdev to PXE for %s" % n.name)
            self.task.add_status_msg(
                msg="Setting node to PXE boot.",
                error=False,
                ctx=n.name,
                ctx_type='node')
            self.exec_ipmi_command(n, Command.set_bootdev, 'pxe')

            time.sleep(3)

            bootdev = self.exec_ipmi_command(n, Command.get_bootdev)

            if bootdev is not None and (bootdev.get('bootdev',
                                                    '') == 'network'):
                self.task.add_status_msg(
                    msg="Set bootdev to PXE.",
                    error=False,
                    ctx=n.name,
                    ctx_type='node')
                self.logger.debug("%s reports bootdev of network" % n.name)
                self.task.success(focus=n.name)
            else:
                self.task.add_status_msg(
                    msg="Unable to set bootdev to PXE.",
                    error=True,
                    ctx=n.name,
                    ctx_type='node')
                self.task.failure(focus=n.name)
                self.logger.warning("Unable to set node %s to PXE boot." %
                                    (n.name))

        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.save()
        return


class PowerOffNode(PyghmiBaseAction):
    """Action to power off a node via IPMI."""

    def start(self):
        self.task.set_status(hd_fields.TaskStatus.Running)
        self.task.save()

        design_status, site_design = self.orchestrator.get_effective_site(
            self.task.design_ref)
        node_list = self.orchestrator.process_node_filter(
            self.task.node_filter, site_design)

        for n in node_list:
            self.logger.debug("Sending set_power = off command to %s" % n.name)
            self.task.add_status_msg(
                msg="Sending set_power = off command.",
                error=False,
                ctx=n.name,
                ctx_type='node')
            self.exec_ipmi_command(n, Command.set_power, 'off')

            i = 18

            while i > 0:
                self.logger.debug("Polling powerstate waiting for success.")
                power_state = self.exec_ipmi_command(n, Command.get_power)
                if power_state is not None and (power_state.get(
                        'powerstate', '') == 'off'):
                    self.task.add_status_msg(
                        msg="Node reports power off.",
                        error=False,
                        ctx=n.name,
                        ctx_type='node')
                    self.logger.debug(
                        "Node %s reports powerstate of off" % n.name)
                    self.task.success(focus=n.name)
                    break
                time.sleep(10)
                i = i - 1

            if power_state is not None and (power_state.get('powerstate', '')
                                            != 'off'):
                self.task.add_status_msg(
                    msg="Node failed to power off.",
                    error=True,
                    ctx=n.name,
                    ctx_type='node')
                self.logger.error("Giving up on IPMI command to %s" % n.name)
                self.task.failure(focus=n.name)

        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.save()
        return


class PowerOnNode(PyghmiBaseAction):
    """Action to power on a node via IPMI."""

    def start(self):
        self.task.set_status(hd_fields.TaskStatus.Running)
        self.task.save()

        design_status, site_design = self.orchestrator.get_effective_site(
            self.task.design_ref)
        node_list = self.orchestrator.process_node_filter(
            self.task.node_filter, site_design)

        for n in node_list:
            self.logger.debug("Sending set_power = off command to %s" % n.name)
            self.task.add_status_msg(
                msg="Sending set_power = on command.",
                error=False,
                ctx=n.name,
                ctx_type='node')
            self.exec_ipmi_command(n, Command.set_power, 'off')

            i = 18

            while i > 0:
                self.logger.debug("Polling powerstate waiting for success.")
                power_state = self.exec_ipmi_command(n, Command.get_power)
                if power_state is not None and (power_state.get(
                        'powerstate', '') == 'on'):
                    self.logger.debug(
                        "Node %s reports powerstate of on" % n.name)
                    self.task.add_status_msg(
                        msg="Node reports power on.",
                        error=False,
                        ctx=n.name,
                        ctx_type='node')
                    self.task.success(focus=n.name)
                    break
                time.sleep(10)
                i = i - 1

            if power_state is not None and (power_state.get('powerstate', '')
                                            != 'on'):
                self.task.add_status_msg(
                    msg="Node failed to power on.",
                    error=True,
                    ctx=n.name,
                    ctx_type='node')
                self.logger.error("Giving up on IPMI command to %s" % n.name)
                self.task.failure(focus=n.name)

        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.save()
        return


class PowerCycleNode(PyghmiBaseAction):
    """Action to hard powercycle a node via IPMI."""

    def start(self):
        self.task.set_status(hd_fields.TaskStatus.Running)
        self.task.save()

        design_status, site_design = self.orchestrator.get_effective_site(
            self.task.design_ref)
        node_list = self.orchestrator.process_node_filter(
            self.task.node_filter, site_design)

        for n in node_list:
            self.logger.debug("Sending set_power = off command to %s" % n.name)
            self.task.add_status_msg(
                msg="Power cycling node via IPMI.",
                error=False,
                ctx=n.name,
                ctx_type='node')
            self.exec_ipmi_command(n, Command.set_power, 'off')

            # Wait for power state of off before booting back up
            # We'll wait for up to 3 minutes to power off
            i = 18

            while i > 0:
                power_state = self.exec_ipmi_command(n, Command.get_power)
                if power_state is not None and power_state.get(
                        'powerstate', '') == 'off':
                    self.logger.debug("%s reports powerstate of off" % n.name)
                    break
                elif power_state is None:
                    self.logger.debug(
                        "No response on IPMI power query to %s" % n.name)
                time.sleep(10)
                i = i - 1

            if power_state.get('powerstate', '') == 'on':
                self.task.add_status_msg(
                    msg="Failed to power down during power cycle.",
                    error=True,
                    ctx=n.name,
                    ctx_type='node')
                self.logger.warning(
                    "Failed powering down node %s during power cycle task" %
                    n.name)
                self.task.failure(focus=n.name)
                break

            self.logger.debug("Sending set_power = on command to %s" % n.name)
            self.exec_ipmi_command(n, Command.set_power, 'on')

            i = 18

            while i > 0:
                power_state = self.exec_ipmi_command(n, Command.get_power)
                if power_state is not None and power_state.get(
                        'powerstate', '') == 'on':
                    self.logger.debug("%s reports powerstate of on" % n.name)
                    break
                elif power_state is None:
                    self.logger.debug(
                        "No response on IPMI power query to %s" % n.name)
                time.sleep(10)
                i = i - 1

            if power_state is not None and (power_state.get('powerstate',
                                                            '') == 'on'):
                self.task.add_status_msg(
                    msg="Node power cycle complete.",
                    error=False,
                    ctx=n.name,
                    ctx_type='node')
                self.task.success(focus=n.name)
            else:
                self.task.add_status_msg(
                    msg="Failed to power up during power cycle.",
                    error=True,
                    ctx=n.name,
                    ctx_type='node')
                self.logger.warning(
                    "Failed powering up node %s during power cycle task" %
                    n.name)
                self.task.failure(focus=n.name)

        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.save()
        return


class InterrogateOob(PyghmiBaseAction):
    """Action to complete a basic interrogation of the node IPMI interface."""

    def start(self):
        self.task.set_status(hd_fields.TaskStatus.Running)
        self.task.save()

        design_status, site_design = self.orchestrator.get_effective_site(
            self.task.design_ref)
        node_list = self.orchestrator.process_node_filter(
            self.task.node_filter, site_design)

        for n in node_list:
            try:
                self.logger.debug(
                    "Interrogating node %s IPMI interface." % n.name)
                powerstate = self.exec_ipmi_command(n, Command.get_power)
                if powerstate is None:
                    raise errors.DriverError()
                self.task.add_status_msg(
                    msg="IPMI interface interrogation yielded powerstate %s" %
                    powerstate.get('powerstate'),
                    error=False,
                    ctx=n.name,
                    ctx_type='node')
                self.task.success(focus=n.name)
            except errors.DriverError:
                self.logger.debug(
                    "Interrogating node %s IPMI interface failed." % n.name)
                self.task.add_status_msg(
                    msg="IPMI interface interrogation failed.",
                    error=True,
                    ctx=n.name,
                    ctx_type='node')
                self.task.failure(focus=n.name)

        self.task.set_status(hd_fields.TaskStatus.Complete)
        self.task.save()
        return
