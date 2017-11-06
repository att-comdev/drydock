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

import yaml
import os
import pkg_resources

def validate_schemas(documents):

    # TODO: need to include handling for multiple yaml files


    # TODO: figure out schema to check aginst using kind
    kind = documents['kind']
    if kind == 'Rack':
        schema_type = 'rack.yaml'


    # This checks the
    schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                 'schemas')
    schema_filename = os.path.join(schema_dir, schema_type)
    schema_file = open(schema_filename,'r')
    schema = yaml.safe_load(schema_file)

    try:
        jsonschema.validate(documents['spec'], schema['data'])
    except:
        raise Exception("Not able to validate.")

    return 'It worked!' # TODO: add a better message :)
