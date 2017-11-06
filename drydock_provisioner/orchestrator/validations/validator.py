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

class Validator():

    def __init__(self):
        self.error_count = 0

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

        for key, value in rule_set.items():
            output = rule_set[key](site_design)
            rule_set[key] = output

        result_status.set_message(rule_set)
        result_status.error_count = self.error_count


        if self.error_count == 0:
            result_status.set_status(hd_fields.ValidationResult.Success)
        else:
            result_status.set_status(hd_fields.ValidationResult.Failure)

        return result_status

    # TODO: actually implement validation logic
    def no_duplicate_IPs_check(site_design):
        messageList = []
        messageList.append()

        return {'message': 'Success1', 'error': False}

    def no_outside_IPs_check(site_design):
        messageList = []
        messageList.append({'message': 'Success2', 'error': False})

        return messageList


rule_set ={
    "unique IPs": Validator.no_duplicate_IPs_check,
    "internal_IPs": Validator.no_outside_IPs_check
}
