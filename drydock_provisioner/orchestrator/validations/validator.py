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

    @classmethod
    def mtu_rational(cls, site_design):
        """
        Ensure that the MTU for each network is equal or less than the MTU defined
        for the parent NetworkLink for that network.

        Ensure that each defined MTU is a rational size, say > 1400 and < 64000
        """
        message_list = []
        site_design = site_design.obj_to_simple()

        network_links = site_design.get('network_links', [])
        networks = site_design.get('networks', [])

        parent_mtu_check = {}

        for network_link in network_links:
            mtu = network_link.get('mtu')
            # check mtu > 1400 and < 64000
            if mtu and (mtu < 1400 or mtu > 64000):
                msg = 'Mtu Error: Mtu must be between 1400 and 64000; on Network Link %s.' % network_link.get('name')
                message_list.append(TaskStatusMessage(msg=msg, error=True, ctx_type='NA', ctx='NA'))

            # add assigned network to dict with parent mtu
            assigned_network = network_link.get('native_network')
            parent_mtu_check[assigned_network] = mtu

        for network in networks:
            network_mtu = network.get('mtu')

            # check mtu > 1400 and < 64000
            if network_mtu and (network_mtu < 1400 or network_mtu > 64000):
                msg = 'Mtu Error: Mtu must be between 1400 and 64000; on Network %s.' % network.get('name')
                message_list.append(TaskStatusMessage(msg=msg, error=True, ctx_type='NA', ctx='NA'))

            name = network.get('name')
            parent_mtu = parent_mtu_check.get(name)
            if network_mtu and parent_mtu:
                # check to make sure mtu for network is <= parent network link
                if network_mtu > parent_mtu:
                    msg = 'Mtu Error: Mtu must be <= the parent Network Link; for Network %s' % (network.get('name'))
                    message_list.append(TaskStatusMessage(msg=msg, error=True, ctx_type='NA', ctx='NA'))

        if not message_list:
            message_list.append(TaskStatusMessage(msg='Mtu', error=False, ctx_type='NA', ctx='NA'))

        return message_list


rule_set = [Validator.mtu_rational, ]
