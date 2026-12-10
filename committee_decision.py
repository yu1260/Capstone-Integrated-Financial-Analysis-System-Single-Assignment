"""Run the baseline Costco valuation and portfolio checks together."""

import argparse
import json

from compare_portfolios import ROOT, compare


def cost_of_capital(settings):
    inputs = settings["discount_rate_inputs"]
    debt_value = inputs["debt_and_finance_leases_usd_m"]
    market_equity = settings["market_quote"]["unadjusted_close_usd"] * inputs["common_shares_m"]
    debt_weight = debt_value / (market_equity + debt_value)
    cost_of_equity = inputs["risk_free_rate"] + inputs["sector_beta"] * inputs["equity_risk_premium"]
    after_tax_debt_cost = inputs["pretax_debt_cost"] * (1 - inputs["tax_rate"])
    return (1 - debt_weight) * cost_of_equity + debt_weight * after_tax_debt_cost


def value_costco(fee_growth, wacc, inputs):
    sales_growth = 0.06
    terminal_growth = 0.025
    working_capital = 692 - 3006
    discounted_cash_flows = []
    forecast = []
    for year in range(1, 6):
        sales_factor = (1 + sales_growth) ** year
        fee_factor = (1 + fee_growth) ** year
        operating_income = (32968 - 27190) * sales_factor + 5907 * fee_factor
        next_working_capital = 692 * sales_factor - 3006 * fee_factor
        working_capital_change = next_working_capital - working_capital
        cash_flow = (
            operating_income * (1 - inputs["tax_rate"])
            + 2674 * sales_factor
            - 7500 * (1 + sales_growth) ** (year - 1)
            - working_capital_change
        )
        working_capital = next_working_capital
        discounted_cash_flows.append(round(cash_flow, 2) / (1 + wacc) ** (year - 0.25))
        forecast.append({
            "fiscal_year": 2026 + year,
            "membership_fee_revenue_usd_m": round(5907 * fee_factor, 2),
            "operating_income_usd_m": round(operating_income, 2),
            "deferred_membership_fees_usd_m": round(3006 * fee_factor, 2),
            "working_capital_change_usd_m": round(working_capital_change, 2),
            "fcff_usd_m": round(cash_flow, 2),
        })
    discounted_terminal = discounted_cash_flows[-1] * (1 + terminal_growth) / (wacc - terminal_growth)
    enterprise_value = sum(discounted_cash_flows) + discounted_terminal
    equity_value = (enterprise_value + 21301 - inputs["debt_and_finance_leases_usd_m"]
                    - 31.47 * inputs["common_shares_m"])
    diluted_shares = inputs["common_shares_m"] + inputs["incremental_dilutive_shares_m"]
    return equity_value / diluted_shares, forecast, enterprise_value, equity_value, discounted_terminal


def committee_decision(settings, portfolios, fee_growth=0.07):
    quote = settings["market_quote"]
    as_of = settings["decision_cutoff"]
    if (quote["date"], quote["ticker"]) != (as_of, settings["ticker"]):
        raise ValueError("COST quote must match the decision date and ticker.")
    if portfolios["as_of"] != as_of:
        raise ValueError("Portfolio comparison must match the decision date.")
    inputs = settings["discount_rate_inputs"]
    wacc = cost_of_capital(settings)
    fair_value, forecast, enterprise_value, equity_value, terminal_pv = value_costco(fee_growth, wacc, inputs)
    entry_price = fair_value * settings["entry_price_to_base_dcf"]
    price_passes = quote["unadjusted_close_usd"] <= entry_price
    portfolio_failures = {}
    if "base" in portfolios:
        for name, result in {"Base case": portfolios["base"], **portfolios["stresses"]}.items():
            failures = result["hypothetical"]["failures"]
            if failures:
                portfolio_failures[name] = failures
    else:
        portfolio_failures["Base case"] = [portfolios["status"]]
    reasons = []
    if not price_passes:
        reasons.append("Market close exceeds the maximum entry price.")
    if portfolio_failures:
        reasons.append("The hypothetical allocation did not clear the portfolio checks.")
    return {
        "as_of": as_of,
        "ticker": settings["ticker"],
        "membership_fee_growth": fee_growth,
        "forecast": forecast,
        "wacc": wacc,
        "diluted_shares_m": inputs["common_shares_m"] + inputs["incremental_dilutive_shares_m"],
        "enterprise_value_usd_m": round(enterprise_value, 2),
        "equity_value_usd_m": round(equity_value, 2),
        "terminal_value_pv_usd_m": round(terminal_pv, 2),
        "market_close_usd": quote["unadjusted_close_usd"],
        "base_dcf_usd": round(fair_value, 2),
        "maximum_entry_price_usd": round(entry_price, 2),
        "valuation_pass": price_passes,
        "portfolio_pass": not portfolio_failures,
        "portfolio_failures": portfolio_failures,
        "recommended_cost_weight": 0 if reasons else settings["maximum_position_weight"],
        "blocking_reasons": reasons,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fee-growth", type=float, choices=(0.07, 0.05), default=0.07)
    args = parser.parse_args()
    settings = json.loads((ROOT / "docs" / "project-settings.json").read_text(encoding="utf-8"))
    portfolios = compare(ROOT / "data" / "monthly-adjusted-prices.csv", settings)
    print(json.dumps(committee_decision(settings, portfolios, args.fee_growth), indent=2))
