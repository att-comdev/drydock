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
import jsonschema

def validate_schema(documents):
    """validates the yaml schema"""

    for data in documents:
        kind = data.get('kind')
        if kind == 'BaremetalNode':
            schema_type = 'baremetalNode.yaml'
        elif kind == 'BootAction':
            schema_type = 'bootaction.yaml'
        elif kind == 'HardwareProfile':
            schema_type = 'hardwareProfile.yaml'
        elif kind == 'HostProfile':
            schema_type = 'hostProfile.yaml'
        elif kind == 'Network':
            schema_type = 'network.yaml'
        elif kind == 'NetworkLink':
            schema_type = 'networkLink.yaml'
        elif kind == 'Rack':
            schema_type = 'rack.yaml'
        elif kind == 'Region':
            schema_type = 'region.yaml'
        else:
            return 'Schema kind is unsupported for %s' % kind

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, schema_type)

        try:
            schema_file = open(schema_filename,'r')
            schema = yaml.safe_load(schema_file)
            jsonschema.validate(data['spec'], schema['data'])
        except Exception as e:
            return 'Validation Failed for yaml kind %s because %s' % (kind, str(e))

    return 'Validation Succesful'
