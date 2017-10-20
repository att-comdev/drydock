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
"""Test that rack models are properly parsed."""

import yaml
import jsonschema
import pkg_resources
import os
import shutil
import pytest

from jsonschema.exceptions import ValidationError

class TestClass(object):
    def test_barmetalnode_validate(self, input_files):
        input_file = input_files.join("baremetalNode.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner', 'schemas')
        schema_filename = os.path.join(schema_dir, 'baremetalNode.yaml')
        schema_file = open(schema_filename, 'r') # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(str(input_file),'r') # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema)

    def test_baremetalnode_invalidate(self, input_files):
        input_file = input_files.join("invalid_baremetalNode.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner', 'schemas')
        schema_filename = os.path.join(schema_dir, 'baremetalNode.yaml')
        schema_file = open(schema_filename, 'r') # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(str(input_file),'r') # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    @pytest.fixture(scope='module')
    def input_files(self, tmpdir_factory, request):
        tmpdir = tmpdir_factory.mktemp('data')
        samples_dir = os.path.dirname(str(
            request.fspath)) + "/" + "../yaml_samples"
        samples = os.listdir(samples_dir)

        for f in samples:
            src_file = samples_dir + "/" + f
            dst_file = str(tmpdir) + "/" + f
            shutil.copyfile(src_file, dst_file)

        return tmpdir
