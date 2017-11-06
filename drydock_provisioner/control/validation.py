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

import falcon
import yaml
import json

from drydock_provisioner import policy
from drydock_provisioner.control.base import StatefulResource

class ValidationResource(StatefulResource):
    """
    Drydock validation endpoint
    """

    def __init__(self, orchestrator=None, **kwargs):
        """Object initializer.

        :param orchestrator: instance of orchestrator.Orchestrator
        """
        super().__init__(**kwargs)
        self.orchestrator = orchestrator


    @policy.ApiEnforcer('physical_provisioner:read_data')
    def on_post(self, req, resp):

        try:
            json_data = self.req_json(req)
            design_ref = json_data.get('href')

            if design_ref is None:
                raise Exception("Empty Request")

            message =  self.orchestrator.get_effective_site(design_ref)

            # TODO: Will need to format message?
            # Might need to not set response here since we want to include all
            # failure messages, so it won't throw error

            resp.status = falcon.HTTP_200
            resp.body = json.dumps(design_ref)
            resp.content_type = 'application/json'

        except Exception as e:
            err_message = str(e)
            resp.status = "Validations Failed %s" % str(e)
            self.error(req, err_message)
            self.return_error(resp, falcon.HTTP_400, err_message)
