import yaml
import jsonschema
import pkg_resources
import os
import shutil
import pytest

from jsonschema.exceptions import ValidationError


class BaseSchemaValidationTest(object):
    def _test_validate_region(self, instance, schema, expect_failure):

        schema_dir = pkg_resources.resource_filename('drydock_provisioner',
                                                     'schemas')
        schema_filename = os.path.join(schema_dir, schema)
        schema_file = open(schema_filename, 'r')
        schema = yaml.safe_load(schema_file)

        if expect_failure:
            with pytest.raises(ValidationError):
                jsonschema.validate(instance['spec'], schema['data'])
        else:
            jsonschema.validate(instance['spec'], schema['data'])


class TestValidation(BaseSchemaValidationTest):
    ##################################################################################################################
    # baremetalNode Unit Test.
    ##################################################################################################################
    def test_validate_baremetalNode(self, input_files):
        input_file = input_files.join("baremetalNode.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'baremetalNode.yaml', False)

    def test_validate_baremetalNode2(self, input_files):
        input_file = input_files.join("baremetalNode2.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'baremetalNode.yaml', False)

    def test_invalidate_baremetalNode(self, input_files):
        input_file = input_files.join("invalid_baremetalNode.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'baremetalNode.yaml', True)

    def test_invalidate_baremetalNode2(self, input_files):
        input_file = input_files.join("invalid_baremetalNode2.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'baremetalNode.yaml', True)

    ##################################################################################################################
    # hardwareProfile Unit Test.
    ##################################################################################################################
    def test_validate_hardwareProfile(self, input_files):
        input_file = input_files.join("hardwareProfile.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'hardwareProfile.yaml', False)

    def test_invalidate_hardwareProfile(self, input_files):
        input_file = input_files.join("invalid_hardwareProfile.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'hardwareProfile.yaml', True)

    ##################################################################################################################
    # hostProfile Unit Test.
    ##################################################################################################################
    def test_validate_hostProfile(self, input_files):
        input_file = input_files.join("hostProfile.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'hostProfile.yaml', False)

    def test_validate_hostProfile2(self, input_files):
        input_file = input_files.join("hostProfile2.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'hostProfile.yaml', False)

    def test_invalidate_hostProfile(self, input_files):
        input_file = input_files.join("invalid_hostProfile.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'hostProfile.yaml', True)

    def test_invalidate_hostProfile2(self, input_files):
        input_file = input_files.join("invalid_hostProfile2.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'hostProfile.yaml', True)

    ##################################################################################################################
    # network Unit Test.
    ##################################################################################################################
    def test_validate_network(self, input_files):
        input_file = input_files.join("network.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', False)

    def test_validate_network2(self, input_files):
        input_file = input_files.join("network2.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', False)

    def test_validate_network3(self, input_files):
        input_file = input_files.join("network3.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', False)

    def test_validate_network4(self, input_files):
        input_file = input_files.join("network4.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', False)

    def test_validate_network5(self, input_files):
        input_file = input_files.join("network5.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', False)

    def test_invalidate_network(self, input_files):
        input_file = input_files.join("invalid_network.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', True)

    def test_invalidate_network2(self, input_files):
        input_file = input_files.join("invalid_network2.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', True)

    def test_invalidate_network3(self, input_files):
        input_file = input_files.join("invalid_network3.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', True)

    def test_invalidate_network4(self, input_files):
        input_file = input_files.join("invalid_network4.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', True)

    def test_invalidate_network5(self, input_files):
        input_file = input_files.join("invalid_network5.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'network.yaml', True)

    ##################################################################################################################
    # networkLink Unit Test.
    ##################################################################################################################
    def test_validate_networkLink(self, input_files):
        input_file = input_files.join("networkLink.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'networkLink.yaml', False)

    def test_validate_networkLink2(self, input_files):
        input_file = input_files.join("networkLink2.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'networkLink.yaml', False)

    def test_validate_networkLink3(self, input_files):
        input_file = input_files.join("networkLink3.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'networkLink.yaml', False)

    def test_invalidate_networkLink(self, input_files):
        input_file = input_files.join("invalid_networkLink.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'networkLink.yaml', True)

    def test_invalidate_networkLink2(self, input_files):
        input_file = input_files.join("invalid_networkLink2.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'networkLink.yaml', True)

    def test_invalidate_networkLink3(self, input_files):
        input_file = input_files.join("invalid_networkLink3.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'networkLink.yaml', True)

    ##################################################################################################################
    # region Unit Test.
    ##################################################################################################################
    def test_validate_region(self, input_files):
        input_file = input_files.join("region.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'region.yaml', False)

    def test_invalidate_region(self, input_files):
        input_file = input_files.join("invalid_region.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'region.yaml', True)

    ##################################################################################################################
    # rack Unit Test.
    ##################################################################################################################
    def test_validate_rack(self, input_files):
        input_file = input_files.join("rack.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'rack.yaml', False)

    def test_invalidate_rack(self, input_files):
        input_file = input_files.join("invalid_rack.yaml")
        instance_file = open(str(input_file), 'r')
        instance = yaml.safe_load(instance_file)

        self._test_validate_region(instance, 'rack.yaml', True)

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
