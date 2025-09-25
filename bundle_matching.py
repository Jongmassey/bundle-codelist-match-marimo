import marimo


__generated_with = "0.16.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import csv

    import marimo as mo
    import pandas as pd

    from matching import matching
    from opencodelists import opencodelists

    return csv, matching, mo, opencodelists, pd


@app.cell
def _(mo, opencodelists):
    dd_org = mo.ui.dropdown(
        options=opencodelists.ORGANISATIONS,
        searchable=True,
        label="OpenCodelists Organisation",
    )
    dd_org
    return (dd_org,)


@app.cell
def _(dd_org, mo, opencodelists):
    def btn_codelists_callback(value):
        if dd_org.value:
            return opencodelists.get_codelists(organisation=dd_org.value)

    btn_codelist_fetch = mo.ui.button(
        disabled=not dd_org.value,
        label="Fetch organisation codelists",
        on_click=btn_codelists_callback,
    )
    btn_codelist_fetch
    return (btn_codelist_fetch,)


@app.cell
def _(btn_codelist_fetch, mo):
    codelists = btn_codelist_fetch.value
    loaded_codelist_text = f"{len(codelists) if codelists else 'No'} codelists loaded"
    mo.md(text=loaded_codelist_text)
    return (codelists,)


@app.cell
def _(mo):
    file_bundle = mo.ui.file(
        filetypes=[".csv"], label="GBD Bundle file (bundle properties csv)"
    )
    file_bundle
    return (file_bundle,)


@app.cell
def _(codelists, csv, file_bundle, matching, mo):
    bundles = list(csv.DictReader(file_bundle.contents().decode("utf-8").splitlines()))

    def btn_match_callback(value):
        if bundles and codelists:
            return matching.run_match(bundles=bundles, codelists=codelists)

    btn_match = mo.ui.button(
        disabled=not (bundles and codelists),
        label="Run bundle name matching",
        on_click=btn_match_callback,
    )
    btn_match
    return (btn_match,)


@app.cell
def _(btn_match, mo, pd):
    mo.stop(predicate=not btn_match.value)
    df = pd.DataFrame(btn_match.value)
    df
    return


if __name__ == "__main__":
    app.run()
