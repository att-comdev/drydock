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
"""Business Logic Validation"""

import drydock_provisioner.objects.fields as hd_fields

from drydock_provisioner.objects.task import TaskStatus
from drydock_provisioner.objects.task import TaskStatusMessage


class Validator():
    def validate_design(self, site_design, result_status=None):
        """Validate the design in site_design passes all validation rules.

        Apply all validation rules to the design in site_design. If result_status is
        defined, update it with validation messages. Otherwise a new status instance
        will be created and returned.

        :param site_design: instance of objects.SiteDesign
        :param result_status: instance of objects.TaskStatus
        """

        if result_status is None:
            result_status = TaskStatus()

        validation_error = False
        for rule in rule_set:
            output = rule(site_design)
            result_status.message_list.extend(output)
            error_msg = [m for m in output if m.error]
            result_status.error_count = result_status.error_count + len(
                error_msg)
            if len(error_msg) > 0:
                validation_error = True

        if validation_error:
            result_status.set_status(hd_fields.ValidationResult.Failure)
        else:
            result_status.set_status(hd_fields.ValidationResult.Success)

        return result_status

    # TODO: (sh8121att) actually implement validation logic
    @classmethod
    def no_duplicate_IPs_check(cls, site_design):
        message_list = []
        message_list.append(TaskStatusMessage(msg='Unique Ip', error=False, ctx_type='NA', ctx='NA'))

        return message_list

    @classmethod
    def boot_storage_rational(cls, site_design):
        """
        Ensures that root volume is defined and is at least 20GB and that
        boot volume is at least 1 GB
        """
        message_list = []
        site_design = site_design.obj_to_simple()

        baremetal_node_list = site_design.get('baremetal_nodes', None)

        root_set = False
        boot_set = False

        if baremetal_node_list is not None:
            for baremetal_node in baremetal_node_list:
                storage_devices_list = baremetal_node.get('storage_devices')

                for storage_device in storage_devices_list:
                    partitions_list = storage_device.get('partitions')

                    if partitions_list is None:
                        """This BaremetalNode does not contain a partition, skip"""
                    else:
                        for host_partition in partitions_list:
                            if host_partition.get('name') == 'root':
                                root_set = True
                                size = host_partition.get('size')
                                size = size.split('g')
                                # if there is no g then not in GB, if size[0] < 20: error
                                if len(size) < 2 or int(size[0]) < 20:
                                    msg = 'Boot Storage Rational Error: Root volume'
                                    msg += ' must be > 20GB; on BaremetalNode'
                                    msg += ' %s' % baremetal_node.get('name')
                                    message_list.append(TaskStatusMessage(
                                        msg=msg, error=True, ctx_type='NA', ctx='NA'))

                            if root_set and host_partition.get('name') == 'boot':
                                boot_set = True
                                # check make sure root has been defined and boot volume
                                # > 1GB
                                size = host_partition.get('size')
                                size = size.split('g')
                                if len(size) < 2 or int(size[0]) < 1:
                                    msg = 'Boot Storage Rational Error: Boot volume'
                                    msg += ' must be > 1GB; on BaremetalNode'
                                    msg += ' %s' % baremetal_node.get('name')
                                    message_list.append(TaskStatusMessage(
                                        msg=msg, error=True, ctx_type='NA', ctx='NA'))

            if not root_set:
                msg = 'Boot Storage Rational Error: Root volume has to be set '
                msg += 'and must be > 20GB on a BaremetalNode'
                message_list.append(TaskStatusMessage(
                    msg=msg, error=True, ctx_type='NA', ctx='NA'))

            if root_set and not boot_set :
                msg = 'Boot Storage Rational Error: Boot volume has to be set '
                msg += 'and must be > 1GB on the BaremetalNode with root volume'
                message_list.append(TaskStatusMessage(
                    msg=msg, error=True, ctx_type='NA', ctx='NA'))

        if len(message_list) == 0:
            message_list.append(
                TaskStatusMessage(
                    msg='Boot Storage Rational', error=False,
                        ctx_type='NA', ctx='NA'))

        return message_list



rule_set = [Validator.no_duplicate_IPs_check,
            Validator.boot_storage_rational,]
