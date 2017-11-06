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
"""Validation

Called from _validate_design

Business logic will be checked here and return a dictionary thats holds
the success and failure messages as it pertains to that logic.

"""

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
        # TODO(sh8121att) actually implement the validation rules defined in the readme

        # num = {'a': 1, 'b': 2, 'c': 3}
        #
        # for ki in num.keys():


        if result_status is None:
            result_status = TaskStatus()

            for key, value in rule_set.items(): #itterate here.
                rule_set[key](site_design)

        result_status.set_message(rule_set)
        result_status.error_count = self.error_count
        # TODO add error count check

        if self.error_count == 0:
            result_status.set_status(hd_fields.ValidationResult.Success)
        else:
            result_status.set_status(hd_fields.ValidationResult.Failure)
        return result_status


    def no_duplicate_IPs_check(site_design):
        messageList = []

        messageList.append('hello')
       # messageList.append({'message': 'failure 1', 'error': False})
       # messageList.append({'message': 'failure 2', 'error': False})

        return messageList

    def no_outside_IPs_check(site_design):
        messageList = []

        messageList.append('world')
        # Increment error_count when implimented
        # messageList.append({'message': 'failure 1', 'error': False})
        # messageList.append({'message': 'failure 2', 'error': False})

        return messageList

rule_set ={
    # 'hello world': 1
    "unique IPs": Validator.no_duplicate_IPs_check,
    "internal_IPs": Validator.no_outside_IPs_check
}










    # example = []
    # failed = False
    #
    # # itterate through rule_set here.
    # for key in rule_set.keys():
    #
    #     result = rule_set(key, 1)
    #
    #     if result == 'Failure':
    #         if failed == False:
    #             example = ('Failure', 'message_call_here')
    #             failed = True
    #         else:
    #             example += ('Failure', 'message_call_here')
    #     else:
    #         if failed == False and result == 'Success':
    #             example = 'Success'