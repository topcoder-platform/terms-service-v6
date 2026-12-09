"""Ensure repeat deployments use exactly the shared denylist references."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch
from copy import deepcopy

spec = importlib.util.spec_from_file_location('deploy', Path(__file__).with_name('deploy.py'))
deploy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deploy)


class DenylistBindingsTest(unittest.TestCase):
    def test_replace_local_preserve_other_and_idempotent(self):
        other = {'name': 'JWT_AUDIENCE', 'valueFrom': '/local/browser-audience'}
        container = {'secrets': [other, {'name': 'ACCESS_CONTROL_BLOCKED_SUBJECTS', 'valueFrom': '/local/block'}]}
        deploy.bind_global_denylists(container)
        expected = [other] + [{'name': name, 'valueFrom': '/config/common/global-appvar/' + name} for name in ['ACCESS_CONTROL_BLOCKED_SUBJECTS', 'ACCESS_CONTROL_BLOCKED_USER_IDS']]
        self.assertEqual(container['secrets'], expected)
        deploy.bind_global_denylists(container)
        self.assertEqual(container['secrets'], expected)

    def test_production_release_binds_issuer_policy_and_guard(self):
        manifest = {'environment': 'prod', 'accountId': '409275337247', 'region': 'us-east-1'}
        prefix = '/config/terms-service-v6/appvar/'
        task = {'containerDefinitions': [{'name': deploy.CONTAINER, 'secrets': [
            {'name': name, 'valueFrom': prefix + name} for name in ('JWT_AUDIENCE', 'VALID_ISSUERS')
        ]}]}
        with patch.object(deploy, 'SUITE_TASK_REQUEST', side_effect=lambda _, task, *args: deepcopy(task)):
            result = deploy.task_request(manifest, task, [], {})
            self.assertEqual(deploy.task_request(manifest, result, [], {}), result)
        refs = {s['name']: s['valueFrom'] for s in result['containerDefinitions'][0]['secrets']}
        self.assertEqual(refs['JWT_ISSUER_POLICIES'], '/config/common/global-appvar/JWT_ISSUER_POLICIES')
        self.assertEqual(refs['VALID_ISSUERS'], prefix + 'RS256_VALID_ISSUERS')
        result['containerDefinitions'][0]['secrets'].append({'name': 'OTHER', 'valueFrom': deploy.ISSUER_POLICY})
        with self.assertRaises(deploy.d.DeployError):
            deploy.validate_runtime(result, manifest)


if __name__ == '__main__':
    unittest.main()
