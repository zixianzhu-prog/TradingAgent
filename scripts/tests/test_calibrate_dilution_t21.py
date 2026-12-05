from calibrate_dilution import share_series, share_growth, calibrate
from exit_multiple_history import ttm_revenue, calculate
from build_financial_scenarios import apply_calibrated_dilution

def facts(values):
    return {'facts': {'dei': {'EntityCommonStockSharesOutstanding': {'units': {'shares': [{'end': f'{y}-06-30', 'filed': f'{y}-07-01', 'val': v} for y,v in values]}}}}}

def test_growth_and_buyback_and_fallback():
    f = facts([(2020,100),(2023, 133.1),(2025, 140)])
    tag, s = share_series(f)
    assert tag and abs(share_growth(s, 5)-((1.4)**(1/5)-1)) < .001
    peer = facts([(2022,100),(2025,133.1)])
    buyback = facts([(2022,100),(2025,80)])
    rows = [{'ticker': 'TEM'}, {'ticker':'SDGR'}, {'ticker':'SOPH'}]
    out = calibrate(rows, {'TEM':peer, 'SDGR':buyback, 'SOPH':{}})['companies']
    assert out['SDGR']['base'] == 0 and 'floored' in out['SDGR']['basis']['base']
    assert out['SOPH']['base'] is not None and 'unavailable' in out['SOPH']['basis']['base']

def test_apply():
    cases = {'cases': {n:{} for n in ('bear','base','bull')}}
    cal = {'bear':.1,'base':.05,'bull':.02,'basis':{n:n for n in cases['cases']}}
    assert apply_calibrated_dilution(cases, cal)
    assert cases['cases']['base']['annual_share_dilution'] == .05
    assert cases['cases']['base']['annual_share_dilution_basis'] == 'base'

def test_historical_ps_point_in_time():
    f = facts([(2023,100)])
    f['facts']['us-gaap'] = {'Revenues': {'units': {'USD': [{'start':'2023-01-01','end':'2023-12-31','filed':'2024-02-01','val':200}, {'start':'2024-01-01','end':'2024-03-31','filed':'2024-05-01','val':60}, {'start':'2023-01-01','end':'2023-03-31','filed':'2023-05-01','val':40}, {'start':'2024-01-01','end':'2024-03-31','filed':'2024-08-01','val':999}]}}}
    assert ttm_revenue(f,'2024-06-30') == 220
    out = calculate([{'ticker':'TEM'}], {'TEM':f}, {'TEM':{'2024-06-28':11}})['years']['2024']
    assert out['median'] == 5 and out['count'] == 1

def test_cli_dilution(tmp_path):
    import json, subprocess, sys
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    source = json.loads((root/'trend-agent/ai-medicine-financials.json').read_text())
    source['companies'] = [next(r for r in source['companies'] if r['ticker'] == 'TEM')]
    inp = tmp_path/'input.json'; inp.write_text(json.dumps(source))
    cal = tmp_path/'cal.json'; cal.write_text(json.dumps({'companies': {'TEM': {'bear':.1,'base':.05,'bull':.02,'basis': {'bear':'b','base':'a','bull':'c'}}}}))
    out = tmp_path/'out.json'
    subprocess.run([sys.executable, str(root/'scripts/build_financial_scenarios.py'), '--financials',str(inp), '--json-output',str(out), '--markdown-output',str(tmp_path/'out.md'), '--dilution',str(cal)], check=True, capture_output=True)
    model = json.loads(out.read_text())['companies'][0]['scenario_model']
    assert model['cases']['base']['annual_share_dilution'] == .05
    assert model['cases']['base']['annual_share_dilution_basis'] == 'a'
