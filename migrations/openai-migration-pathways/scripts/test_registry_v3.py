"""Current documentation regressions; these never invoke a model or a cloud API."""
import copy
import json
import unittest
import evaluate_routes as engine


class RegistryV3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry=json.loads(engine.DEFAULT_REGISTRY.read_text())

    def evaluate(self, date=None, **changes):
        req=dict(models=['GPT-6.2 Sol'],entry_regions=['us-east-1'],geography='US',
                 endpoints=['bedrock-runtime'],apis=['responses'],required_features=[])
        req.update(changes)
        return engine.evaluate(self.registry,req,date or self.registry['snapshot_date'])

    def allowed(self, result):
        return [r for r in result['results'] if r['route']['endpoint'] in result['requirements'].get('endpoints',['bedrock-runtime','bedrock-mantle'])
                and r['route']['api'] in result['requirements'].get('apis',['responses'])]

    def test_new_models_are_distinct_reviewed_routes(self):
        for name in ['GPT-6.2 Astra','GPT-6.2 Sol','GPT-6.1 Terra']:
            rows=self.allowed(self.evaluate(models=[name]))
            self.assertTrue(rows)
            self.assertTrue(all(r['route']['model_id'].startswith(('us.','global.')) for r in rows))

    def test_sol_streaming_schema_astra_remains_unverified(self):
        sol=self.evaluate(required_features=['structured_outputs','streaming'])
        astra=self.evaluate(models=['GPT-6.2 Astra'],required_features=['structured_outputs','streaming'])
        self.assertGreater(sol['summary']['YES'],0)
        self.assertEqual(astra['summary']['YES'],0)

    def test_runtime_search_is_conflict_not_blanket_denial(self):
        rows=self.allowed(self.evaluate(required_features=['web_search'],external_web_access=False))
        geographic=next(r for r in rows if r['route']['inference_mode']=='geographic')
        self.assertEqual(geographic['status'],'VERIFY')
        self.assertTrue(any('conflict' in c['reason'] for c in geographic['checks']))
        outside=self.allowed(self.evaluate(required_features=['web_search'],entry_regions=['us-west-1']))
        self.assertTrue(all(r['status']=='NO' for r in outside))

    def test_cache_reuse_is_not_deletion_limit(self):
        result=self.evaluate(required_features=['prompt_caching'],cache={'mode':'explicit','prefix_tokens':2048,'ttl_minutes':720})
        self.assertTrue(all(r['status']=='NO' for r in result['results']))
        result=self.evaluate(required_features=['prompt_caching'],cache={'mode':'explicit','prefix_tokens':2048,'ttl_minutes':30})
        self.assertGreater(result['summary']['YES'],0)

    def test_watermark_tier_and_partition(self):
        astra=self.evaluate(models=['GPT-6 Astra'],service_tier='ultrafast',required_features=['text_watermarking'])
        self.assertEqual(astra['summary']['YES'],0)
        current=self.evaluate(models=['GPT-6.2 Astra'],service_tier='ultrafast',required_features=['text_watermarking'])
        self.assertGreater(current['summary']['YES'],0)
        gov=self.evaluate(models=['GPT-5.6 Terra'],entry_regions=['us-gov-west-1'],partition='aws-us-gov',geography='US-GOV',required_features=['text_watermarking'])
        self.assertTrue(gov['results'])
        self.assertTrue(all(r['status']=='NO' for r in gov['results']))
        self.assertTrue(all(r['route']['model_id'].startswith('us-gov.') for r in self.allowed(gov)))

    def test_expired_no_becomes_verify_and_hard_filter_remains_no(self):
        result=self.evaluate(date='2027-02-01',required_features=['hosted_file_search'])
        rows=self.allowed(result)
        self.assertTrue(all(r['status']=='VERIFY' for r in rows))
        self.assertTrue(all(r['recorded_status']=='NO' for r in rows))
        self.assertTrue(all(r['evidence_confidence']=='expired' for r in rows))
        disallowed=[r for r in result['results'] if r not in rows]
        self.assertTrue(all(r['status']=='NO' for r in disallowed))
        contradiction=self.evaluate(date='2027-02-01',required_features=['stored_state'],store=False)
        self.assertTrue(all(r['status']=='NO' for r in contradiction['results']))

    def test_old_claim_with_fresh_snapshot_is_not_current(self):
        r=copy.deepcopy(self.registry)
        for route in r['routes']:
            route['features']['hosted_file_search']['reviewed_at']='2026-01-01'
        req=self.evaluate(required_features=['hosted_file_search'])['requirements']
        rows=self.allowed(engine.evaluate(r,req,self.registry['snapshot_date']))
        self.assertTrue(all(x['status']=='VERIFY' for x in rows if x['route']['inference_mode']=='geographic'))

    def test_projects_conflict_and_mutual_exclusion(self):
        rows=self.allowed(self.evaluate(required_features=['custom_projects']))
        self.assertTrue(any(r['status']=='VERIFY' for r in rows))
        rows=self.allowed(self.evaluate(apis=['converse'],required_features=['custom_projects','application_profiles']))
        self.assertTrue(all(r['status']=='NO' for r in rows))

    def test_bma_mcp_and_native_function_gap(self):
        req=dict(contract_type='managed_agent',endpoints=['bedrock'],apis=['agents'],
                 execution_environment='none',mcp_transport='gateway')
        result=self.evaluate(required_features=['remote_mcp','durable_sessions'],**req)
        self.assertTrue(result['results'])
        self.assertTrue(any(r['status']=='VERIFY' for r in result['results']))
        for r in result['results']:
            self.assertEqual(r['route']['endpoint'],'bedrock')
            self.assertTrue(any('BMA model support' in c['reason'] for c in r['checks']))
        result=self.evaluate(required_features=['client_tools'],**req)
        self.assertTrue(all(r['status']=='NO' for r in result['results']))
        result=self.evaluate(required_features=[],store=False,**req)
        self.assertTrue(all(r['status']=='NO' for r in result['results']))

    def test_bma_unsupported_region_and_transport(self):
        req=dict(contract_type='managed_agent',endpoints=['bedrock'],apis=['agents'])
        result=self.evaluate(entry_regions=['eu-west-1'],**req)
        self.assertEqual(result['results'],[])
        result=self.evaluate(mcp_transport='direct_http',**req)
        self.assertTrue(all(r['status']=='NO' for r in result['results']))

    def test_retention_psp_not_a_new_mode(self):
        with self.assertRaisesRegex(ValueError,'Unknown retention mode'):
            self.evaluate(retention_mode='psp')
        rows=self.allowed(self.evaluate(private_safety_processing='customer_storage_required'))
        self.assertTrue(any(r['status']=='VERIFY' for r in rows))
        result=self.evaluate(effective_retention_mode='none',store=True)
        self.assertTrue(all(r['status']=='NO' for r in result['results']))

    def test_source_parameters_not_bedrock_parity(self):
        model=next(m for m in self.registry['models'] if m['name']=='GPT-6.2 Sol')
        self.assertEqual(model['source_contract']['migration']['scope'],'direct_openai')
        self.assertIn('temperature',model['source_contract']['migration']['remove_parameters'])
        result=self.evaluate(required_features=['background'],completion_window_hours=2)
        self.assertEqual(result['summary']['YES'],0)

    def test_promotional_rows_expire(self):
        for day,expected in [('2027-02-28',True),('2027-03-01',False)]:
            result=self.evaluate(date=day,models=['GPT-6.2 Astra'])
            rows=[p for p in result['results'][0]['pricing']['rows'] if 'Ultrafast' in p['section']]
            self.assertTrue(rows)
            self.assertTrue(all(p['applicable_on_evaluation_date']==expected for p in rows))

    def test_v2_saved_example_reproduces_exactly(self):
        folder=engine.DEFAULT_REGISTRY.parent.parent/'examples/discovery-report/compatibility'
        registry=json.loads((folder/'data/capabilities.json').read_text())
        requirements=json.loads((folder/'requirements.json').read_text())
        saved=json.loads((folder/'evaluation.json').read_text())
        self.assertEqual(engine.evaluate(registry,requirements,saved['evaluated_at']),saved)
        with self.assertRaisesRegex(ValueError,'v3 registry'):
            engine.evaluate(registry,{**requirements,'contract_type':'managed_agent'})


if __name__=='__main__':
    unittest.main()
