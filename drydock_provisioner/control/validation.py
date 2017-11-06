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

from drydock_provisioner.control.base import BaseResource
from drydock_provisioner.control.validate_schema import validate_schema

class ValidationResource(BaseResource):
    """
    Drydock validation endpoint
    """

    # TODO: figure out policy enforment
    # @policy.enforce('')
    def on_post(self, req, resp):

        try:
            documents = req_yaml(req)
            if documents is None:
                raise Exception('Request is Empty')
            yaml_documents = list(documents)

            message = {
                'valid': validate_schema(yaml_documents)
            }

            resp.status = falcon.HTTP_200
            resp.body = json.dumps(message)
            resp.content_type = 'application/json'

        except Exception as e:
            err_message = str(e)
            self.error(req.context, err_message)
            self.return_error(
                resp, falcon.HTTP_400, err_message)


def req_yaml(req):
    if req.content_length is None or req.content_length == 0:
        return None

    raw_body = req.stream.read(req.content_length or 0)

    if raw_body is None:
        return None

    try:
        documents = yaml.safe_load_all(raw_body.decode('utf-8'))
        raise Exception(yaml.safe_dump_all(documents))
    except yaml.YAMLError as jex:
        self.error(
            req.context,
            "Invalid YAML in request: \n%s" % raw_body.decode('utf-8'))
        raise Exception("%s: Invalid YAML in body: %s" % (req.path, jex))
