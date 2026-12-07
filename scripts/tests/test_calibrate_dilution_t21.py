from calibrate_dilution import share_series, share_growth, calibrate, cleaned_history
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
    out = calibrate(rows, {'TEM':peer, 'SDGR':buyback, 'SOPH':{}}, {t: [{'form':'10-K', 'date':'2020-01-01'}] for t in ('TEM','SDGR','SOPH')})['companies']
    assert out['SDGR']['base'] == 0 and 'floored' in out['SDGR']['basis']['base']
    assert out['SOPH']['base'] is not None and 'unavailable' in out['SOPH']['basis']['base']

def test_apply():
    cases = {'cases': {n:{} for n in ('bear','base','bull')}}
    cal = {'bear':.1,'base':.05,'bull':.02,'basis':{n:('company post-listing CAGR' if n=='base' else n) for n in cases['cases']}}
    assert apply_calibrated_dilution(cases, cal)
    assert cases['cases']['base']['annual_share_dilution'] == .05
    assert cases['cases']['base']['annual_share_dilution_basis'] == 'company post-listing CAGR'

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
    cal = tmp_path/'cal.json'; cal.write_text(json.dumps({'companies': {'TEM': {'bear':.1,'base':.05,'bull':.02,'basis': {'bear':'b','base':'company post-listing CAGR','bull':'c'}}}}))
    out = tmp_path/'out.json'
    subprocess.run([sys.executable, str(root/'scripts/build_financial_scenarios.py'), '--financials',str(inp), '--json-output',str(out), '--markdown-output',str(tmp_path/'out.md'), '--dilution',str(cal)], check=True, capture_output=True)
    model = json.loads(out.read_text())['companies'][0]['scenario_model']
    assert model['cases']['base']['annual_share_dilution'] == .05
    assert model['cases']['base']['annual_share_dilution_basis'] == 'company post-listing CAGR'


def test_ipo_and_acquisition_are_removed():
    series = [('2020-06-30',100), ('2021-06-30',200), ('2022-06-30',220), ('2023-06-30',440), ('2024-06-30',484)]
    filings = [{'form':'424B4','date':'2020-07-01'}, {'form':'8-K','date':'2023-04-01','items':'2.01'}]
    adjusted, years, _ = cleaned_history(series, filings)
    assert adjusted[0] == ('2022-06-30',220)
    assert adjusted[1][1] == 220 and years == ['2023']
    assert abs(share_growth(adjusted, 2) - (1.1**.5-1)) < .001

def test_peer_winsorization_and_short_history_fallback():
    rows = [{'ticker':'AAA'}, {'ticker':'BBB'}, {'ticker':'CCC'}]
    data = {'AAA': facts([(2021,100),(2024,800)]), 'BBB':facts([(2021,100),(2024,133.1)]), 'CCC':facts([(2023,100),(2024,110)])}
    filings = {'AAA':[{'form':'10-K','date':'2019-01-01'}], 'BBB':[{'form':'10-K','date':'2019-01-01'}], 'CCC':[{'form':'424B4','date':'2022-01-01'}]}
    out = calibrate(rows, data, filings)['companies']
    assert out['CCC']['base'] is not None and out['CCC']['base'] < .15
    assert out['CCC']['peerQuartiles']['q3'] <= .15
    assert 'less than 2 years' in out['CCC']['basis']['base']

def test_acquisition_note():
    rows = [{'ticker':'AAA'}, {'ticker':'BBB'}]
    data = {'AAA':facts([(2020,100),(2021,110),(2022,220),(2023,242)]), 'BBB':facts([(2020,100),(2023,120)])}
    filings = {'AAA':[{'form':'10-K','date':'2018-01-01'}, {'form':'S-4','date':'2022-01-01'}], 'BBB':[{'form':'10-K','date':'2018-01-01'}]}
    out = calibrate(rows, data, filings)['companies']['AAA']
    assert '剔除 2022 年换股收购' in out['basis']['base']
    assert out['threeYear'] < .1


def test_peer_based_dilution_is_not_applied():
    from build_financial_scenarios import apply_calibrated_dilution
    cases = {'cases': {'bear': {'annual_share_dilution': .08}, 'base': {'annual_share_dilution': .05}, 'bull': {'annual_share_dilution': .03}}}
    cal = {'bear': .02, 'base': .01, 'bull': 0, 'basis': {'bear': 'x', 'base': 'same industry peers median; company history unavailable', 'bull': 'y'}}
    assert apply_calibrated_dilution(cases, cal) is None
    assert cases['cases']['base']['annual_share_dilution'] == .05


def test_burn_implied_gap_and_caps():
    from calibrate_dilution import burn_calibration, calibrate
    def financial(cash, flow, sbc=20e6):
        return {'facts': {'us-gaap': {
            'CashAndCashEquivalentsAtCarryingValue': {'units': {'USD': [{'end':'2025-12-31','filed':'2026-02-01','val':cash}]}},
            'ShareBasedCompensation': {'units': {'USD': [{'start':'2025-01-01','end':'2025-12-31','filed':'2026-02-01','val':sbc}]}},
            'NetCashProvidedByUsedInOperatingActivities': {'units': {'USD': [{'start':'2025-01-01','end':'2025-12-31','filed':'2026-02-01','val':flow}]}}}}}
    assert burn_calibration(financial(600e6, -100e6), 1000)['base'] == .02
    b = burn_calibration(financial(100e6, -100e6), 1000)
    assert abs(b['base'] - (1.4**.2 - 1 + .02)) < 1e-12
    high = burn_calibration(financial(0, -1000e6), 1)
    assert (high['base'], high['bear'], high['bull']) == (.25, .25, .25)
    row = {'ticker':'NEW', 'price':10, 'shares':100e6}
    result = calibrate([row], {'NEW':financial(100e6, -100e6)}, {'NEW':[{'form':'424B4','date':'2024-01-01'}]})['companies']['NEW']
    assert result['basis']['base'].startswith('burn-implied')
    cases = {'cases': {n:{} for n in ('bear','base','bull')}}
    assert apply_calibrated_dilution(cases, result)
    assert cases['cases']['base']['annual_share_dilution'] == result['base']
    result['basis']['base'] = 'burn-implied: 5-year funding gap / market cap'
    assert apply_calibrated_dilution(cases, result) is None
    assert burn_calibration(financial(600e6, -100e6, 0), 1000)['base'] == 0
    assert burn_calibration(financial(600e6, -100e6, 300e6), 1000)['bull'] == .15
    missing = financial(600e6, -100e6)
    del missing['facts']['us-gaap']['ShareBasedCompensation']
    assert burn_calibration(missing, 1000) is None

def test_trailing_cash_flow_uses_prior_ytd():
    from calibrate_dilution import trailing_operating_cash_flow
    flows = [{'start':'2024-01-01','end':'2024-09-30','filed':'2024-11-01','val':-60},
             {'start':'2024-01-01','end':'2024-12-31','filed':'2025-02-01','val':-100},
             {'start':'2025-01-01','end':'2025-09-30','filed':'2025-11-01','val':-90}]
    assert trailing_operating_cash_flow({'facts':{'us-gaap':{'NetCashProvidedByUsedInOperatingActivities':{'units':{'USD':flows}}}}}) == -130
