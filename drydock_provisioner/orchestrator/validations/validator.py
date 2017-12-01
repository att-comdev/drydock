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
import json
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
    def storage_partitioning(cls, site_design):
        """
        Checks storage partitioning
        """
        message_list = []
        site_design = site_design.obj_to_simple()

        baremetal_nodes = site_design.get('baremetal_nodes')
        # add check for empty baremetal_nodes

        volume_group_check_list = []

        for baremetal_node in baremetal_nodes:
            storage_devices_list = baremetal_node.get('storage_devices')

            for storage_device in storage_devices_list:
                partitions_list = storage_device.get('partitions')
                volume_group = storage_device.get('volume_group')
                #
                # print("P")
                # print(partitions_list)
                # print('V')
                # print(volume_group)

                # error if both or neither is defined
                if ((partitions_list is None and volume_group is None)
                    or (partitions_list is not None and volume_group is not None)):
                    msg = 'Storage Partitioning Error: Either a volume group '
                    msg += 'OR partitions must be defined for each storage '
                    msg += 'device; on BaremetalNode '
                    msg += '%s' % baremetal_node.get('name')
                    message_list.append(TaskStatusMessage(
                        msg=msg, error=True, ctx_type='NA', ctx='NA'))

                if volume_group is not None:
                    volume_group_check_list.append(volume_group)

                    if partitions_list is not None:
                        for partition in partitions_list:
                            volume_group = partition.get('volume_group')
                            fstype = partition.get('fstype')

                            # error if both or neither is defined
                            if ((volume_group is None and fstype is None) or
                                    (volume_group is not None and fstype is not None)):
                                msg = 'Storage Partitioning Error: Either a '
                                msg += 'volume group OR file system must be '
                                msg += 'defined defined in a sigle partition; on '
                                msg += 'BaremetalNode %s' % baremetal_node.get('name')
                                message_list.append(TaskStatusMessage(
                                    msg=msg, error=True, ctx_type='NA', ctx='NA'))

                            if volume_group is not None:
                                volume_group_check_list.append(volume_group)

            # check volume group is assigned to a partition or storage device
            volume_groups = baremetal_node.get('volume_groups')
            for volume_group in volume_groups:
                if volume_group.get('name') not in volume_group_check_list:
                    # update error msg
                    msg = 'Storage Partitioning Error: A volume group must be '
                    msg += 'assigned to a storage device or partition; '
                    msg += 'volume group %s ' % volume_group.get('name')
                    msg += 'on BaremetalNode %s' % baremetal_node.get('name')
                    message_list.append(TaskStatusMessage(
                        msg=msg, error=True, ctx_type='NA', ctx='NA'))


        if len(message_list) == 0:
            message_list.append(
                TaskStatusMessage(
                    msg='Storage Partitioning', error=False,
                        ctx_type='NA', ctx='NA'))

        return message_list


rule_set = [Validator.no_duplicate_IPs_check,
            Validator.storage_partitioning]
