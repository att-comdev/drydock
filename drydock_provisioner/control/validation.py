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

from drydock_provisioner.control.base import BaseResource
from drydock_provisioner.control.validate_schema import validate_schemas

class ValidationResource(BaseResource):
    """
    Drydock validation endpoint
    """

    # TODO: figure out policy enforment
    # @policy.enforce('')
    def on_post(self, req, resp):

        documents = req.content

        try:
            doc = yaml.safe_load(documents)

            message = {
                'valid': validate_schemas(docs)
            }

            resp.status = falcon.HTTP_200
            resp.body = json.dumps(message)
            resp.content_type = 'application/json'

        except Exception:
            err_message = 'Failed to validate...'
            self.error(req.context, err_message)
            self.return_error(
                resp, falcon.HTTP_400, err_message)
