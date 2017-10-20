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
    ##################################################################################################################
    # baremetalnode Unit Test.
    ##################################################################################################################
    def test_barmetalnode_validate(self, input_files):
        input_file = input_files.join("baremetalNode.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'baremetalNode.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_barmetalnode2_validate(self, input_files):
        input_file = input_files.join("baremetalNode2.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'baremetalNode.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema)

    def test_baremetalnode_invalidate(self, input_files):
        input_file = input_files.join("invalid_baremetalNode.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'baremetalNode.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema['data'])

    def test_baremetalnode2_invalidate(self, input_files):
        input_file = input_files.join("invalid_baremetalNode2.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'baremetalNode.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema['data'])

    ##################################################################################################################
    # hardwareProfile Unit Test.
    ##################################################################################################################
    def test_hardwareProfile_validate(self, input_files):
        input_file = input_files.join("hardwareProfile.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'hardwareProfile.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema)

    def test_hardwareProfile_invalidate(self, input_files):
        input_file = input_files.join("invalid_hardwareProfile.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'hardwareProfile.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema['data'])

    ##################################################################################################################
    # hostProfile Unit Test.
    ##################################################################################################################
    def test_hostProfile_validate(self, input_files):
        input_file = input_files.join("hostProfile.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'hostProfile.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_hostProfile2_validate(self, input_files):
        input_file = input_files.join("hostProfile2.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'hostProfile.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_hostProfile_invalidate(self, input_files):
        input_file = input_files.join("invalid_hostProfile.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'hostProfile.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    def test_hostProfile2_invalidate(self, input_files):
        input_file = input_files.join("invalid_hostProfile2.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'hostProfile.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    ##################################################################################################################
    # network Unit Test.
    ##################################################################################################################
    def test_network_validate(self, input_files):
        input_file = input_files.join("network.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_network2_validate(self, input_files):
        input_file = input_files.join("network2.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_network3_validate(self, input_files):
        input_file = input_files.join("network3.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_network4_validate(self, input_files):
        input_file = input_files.join("network4.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_network5_validate(self, input_files):
        input_file = input_files.join("network5.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_network_invalidate(self, input_files):
        input_file = input_files.join("invalid_network.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    def test_network2_invalidate(self, input_files):
        input_file = input_files.join("invalid_network2.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    def test_network3_invalidate(self, input_files):
        input_file = input_files.join("invalid_network3.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    def test_network4_invalidate(self, input_files):
        input_file = input_files.join("invalid_network4.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    def test_network5_invalidate(self, input_files):
        input_file = input_files.join("invalid_network5.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'network.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    ##################################################################################################################
    # networkLink Unit Test.
    ##################################################################################################################
    def test_networkLink_validate(self, input_files):
        input_file = input_files.join("networkLink.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'networkLink.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema)

    def test_networkLink2_validate(self, input_files):
        input_file = input_files.join("networkLink2.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'networkLink.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema)

    def test_networkLink3_validate(self, input_files):
        input_file = input_files.join("networkLink3.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'networkLink.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema)

    def test_networkLink_invalidate(self, input_files):
        input_file = input_files.join("invalid_networkLink.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'networkLink.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema['data'])

    def test_networkLink2_invalidate(self, input_files):
        input_file = input_files.join("invalid_networkLink2.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'networkLink.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema['data'])

    def test_networkLink3_invalidate(self, input_files):
        input_file = input_files.join("invalid_networkLink3.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'networkLink.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema['data'])

    ##################################################################################################################
    # rack Unit Test.
    ##################################################################################################################
    def test_rack_validate(self, input_files):
        input_file = input_files.join("rack.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'rack.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_rack_invalidate(self, input_files):
        input_file = input_files.join("invalid_rack.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'rack.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    ##################################################################################################################
    # region Unit Test.
    ##################################################################################################################
    def test_region_validate(self, input_files):
        input_file = input_files.join("region.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'region.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        jsonschema.validate(instance['spec'], schema['data'])

    def test_region_invalidate(self, input_files):
        input_file = input_files.join("invalid_region.yaml")

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, 'region.yaml')
        schema_file = open(
            schema_filename,
            'r')  # replace schema.yaml with the schema you want to test
        schema = yaml.safe_load(schema_file)

        instance_file = open(
            str(input_file), 'r'
        )  # replace data.yaml with the example you want to try to validate
        instance = yaml.safe_load(instance_file)

        with pytest.raises(ValidationError):
            jsonschema.validate(instance['spec'], schema)

    ##################################################################################################################
    # Fixtures to be used for Unit Test.
    ##################################################################################################################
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
