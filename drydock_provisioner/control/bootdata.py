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
"""Handle resources for boot action API endpoints. """

import falcon

import drydock_provisioner.objects as objects
from .base import StatefulResource


class BootactionResource(StatefulResource):
    def __init__(self, orchestrator=None, **kwargs):
        super().__init__(**kwargs)
        self.orchestrator = orchestrator

    def on_post(self, req, resp, action_id):
        """Post status messages or final status for a boot action.

        This endpoint does not use the standard oslo_policy enforcement as this endpoint
        is accessed by unmanned nodes. Instead it uses a internal key authentication

        :param req: falcon request
        :param resp: falcone response
        :param action_id: 128-bit ULID ID of the boot action
        """
        req.get_header(
            'X-Bootaction-Key', default='').decode('utf-8')


class BootactionUnitsResource(StatefulResource):
    def __init__(self, orchestrator=None, **kwargs):
        super().__init__(**kwargs)
        self.orchestrator = orchestrator

    def on_get(self, req, resp, hostname):
        try:
            ba_ctx = self.state_manager.get_boot_action_context(hostname)
        except Exception as ex:
            self.logger.error(
                "Error locating boot action for %s" % hostname, exc_info=ex)
            raise falcon.HTTPInternalServerError()

        BootactionUtils.check_auth(ba_ctx, req)

        try:
            self.state_manager.get_task(ba_ctx['task_id'])
        except Exception as ex:
            raise falcon.HTTPInternalServerError(str(ex))


class BootactionFilesResource(StatefulResource):
    def __init__(self, orchestrator=None, **kwargs):
        super().__init__(**kwargs)
        self.orchestrator = orchestrator

    def on_get(self, req, resp, hostname):
        pass


class BootactionUtils(objects):
    """Utility class shared by Boot Action API resources."""

    @staticmethod
    def check_auth(ba_ctx, req):
        """Check request authentication based on boot action context.

        Raise proper Falcon exception if authentication fails, otherwise
        silently return

        :param ba_ctx: Boot Action context from database
        :param req: The falcon request object of the API call
        """
        identity_key = req.get_header('X-Bootaction-Key', default='')

        if identity_key == '':
            raise falcon.HTTPUnauthorized(
                title='Unauthorized',
                description='No X-Bootaction-Key',
                challenges=['Bootaction-Key'])

        if ba_ctx['identity_key'] != identity_key:
            raise falcon.HTTPForbidden(
                title='Unathorized', description='Invalid X-Bootaction-Key')
