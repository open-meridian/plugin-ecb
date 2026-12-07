# Changelog

## 0.7.0

- SDK 0.38.0, contract 31: runs on a core of contract 31, which refuses older plugins.
- Each poll the ECB answers records its dataset's liveness, so "Last heard" shows when the ECB last answered.

## 0.6.1

SDK 0.37.1: waits for a lost sidecar; a raw record kept from two threads at
once waits instead of being dropped; its storage is read once registered, on
an instance run as shards or with a standby pod the shard's own folder.

## 0.6.0

On open-meridian 0.36.0, contract 30 (nothing new in the contract), on core
aae501d's harness.

- **The euro area yield curves, `ecb_yc`** (the product owner, item 128,
  Tier 0, 2026-11-19; the dataset's key proposed here, the product owner's
  to approve). A third dataset from the same Data Portal, its `YC`
  dataflow: the AAA and all-ratings euro area government bond curves, each
  one record and its points rows (curve.py, curve_feed.py). Each curve's
  spot rate is recorded as a `zero` rate and its par yield as a
  `par_yield` (item 130), in per cent, continuously compounded as the ECB
  states both (`rates.CONTINUOUS`, as plugin-fed-board records the Board's
  zero curve), at 3, 6 and 9 months and every whole year to 30; its
  instantaneous forwards and Svensson parameters are not read (item 131).
  Pushed hourly from the current range, `If-Modified-Since`; any past day
  from 6 September 2004 pulled on a want, nothing backfilled unasked;
  Frankfurt's day; TARGET's calendar; `gap_recovery` `backfill`. Its terms
  in words (`declared.YC_TERMS`): the ECB's website's, then the curves'
  page: MTS's prices and Fitch's ratings, for public information only, not
  for calculating price or yield quotations.
- **Each curve's record** is named by the ECB's key for it as a symbol at
  `ecb` (`YC.B.U2.EUR.4F.G_N_A.SV_C_YM`, `YC.B.U2.EUR.4F.G_N_C.SV_C_YM`).
  The platform seeds neither yet: until a deployment holds them, each is
  reported missing, never minted, and its rates wait.
- **The data suite** presents `a-curve-for-a-date` and
  `a-tenor-not-published` (a tenor the ECB leaves out of a day is no row).
- **Pages:** Connection's Sources and Datasets' Records are each a tab of
  their own (`?tab=sources`, `?tab=records`, as plugin-fed-board's), so
  each page still fits one screen with a third source and dataset; the
  Records tab lists the two curves beside €STR's records and the
  currencies. The tools answer every tab, as before, with `curves` beside
  `rates` in `read_datasets`.
- **Sample data** adds the curves' points as received on 2026-11-19, from 3
  August to 17 November 2026.

## 0.5.0

On open-meridian 0.36.0, contract 30, on core aae501d's harness (contract v30,
chart 0.1.538).

- **The ECB's terms in words** (ruling 1032): `licence_default` is gone from
  the contract. `meridian plugin migrate --to 0.36.0` wrote the shared
  licence as words ("Kept by the lake; derived use not restricted; display
  allowed."), which said what the lake did; each dataset now describes the
  ECB's terms (`declared.FX_TERMS`, `ESTR_TERMS`): free, no key; free use
  with the ECB cited as the source, a change stated, buyers of a product
  including it told it is free; the reference rates for information only;
  no charge or licence for €STR. The Datasets page draws each dataset's own
  words in place of its fixed "kept, derived use, display; cite the ECB".
  The plugin declares no licence: until a deployment admin sets one on Data
  sources, the lake keeps the rows and reads every use right restrictively.
- **How a gap is recovered** (W10.14): both datasets `backfill` -- the
  portal serves every past day. No sessions calendar (reference rates, not a
  traded session), no `most_shards`.
- **Pins**: open-meridian 0.36.0 and its base by digest; meridian 0.1.60 in
  the check workflow; core's runtime and harness at `aae501d`, by digest.

## 0.4.0

On open-meridian 0.35.2, contract v29 (rulings 1001 to 1005 and 1009 to 1023:
each role one class), on core v29's harness.

- **Each role one class:** `Feed` is the data role's class
  (`meridian.roles.data.Role`), its acts made on itself, and the SDK's
  `Wants`, `rates.Feed` (€STR's, given the same class) and `Latency` given
  it (ruling 1023); TARGET's calendar is read through it. `__main__`'s
  `Lake` holds €STR's work beside it and registers it with `meridian.run`,
  which delivers the settings to `on_settings` before anything is heard,
  hands it the lake's wants, serves the pages and sets the figures; its
  hourly check of the rates and €STR, tending, the licences' read and the
  feed delay's report are its `run`, started again after a backoff should
  it fail. The hand-wired tasks and signal handling are gone.
- **The settings, typed:** `on_settings` receives the declared class, whose
  `.values` (open-meridian 0.35.2) holds the storage kind's window settings
  beside its fields, read as before.
- **The suite's v29 cases:** a derived series and a pool's factor not
  presented, with why.
- **Tests and preview:** the role class bound to the suite's `Recorder`
  (`recorder.bind`), what it hears handed by `recorder.hear`.
- **e2e:** the reader a role class run with `meridian.run_async`.
- **The pins:** open-meridian 0.35.2 and plugin-python:0.35.2 by tag and
  digest (`meridian plugin migrate --to 0.35.1`, then `--to 0.35.2`); core v29's runtime and
  harness at `1ae36f0` (chart 0.1.339) by digest; `meridian` 0.1.57 in
  check.yaml (was 0.1.52).

## 0.3.1

SDK 0.33.4: raw-record writes and enum conversion fixes (ruling 937).

- **The pins:** open-meridian 0.33.1 to 0.33.4, and plugin-python:0.33.4 by
  tag and digest (`meridian plugin migrate --to 0.33.4`: only the pins move),
  and the pin README.md states beside them.

## 0.3.0

On open-meridian 0.33.1, contract v28 (plugin-common-v28), on core v28's
harness.

- **The feed delay, reported** (ruling 518, required again from contract
  v28): each rate and price recorded unasked or for a standing want has its
  age at the edge recorded from its published time (`roles.Latency` on the
  SDK's `Wants`), reported every 10 seconds (`ReportLatency`);
  `reports-its-feed-delay` is presented on the current rates read.
- **The suite's v28 cases** (ruling 602): option chains, filings, holdings,
  corporate actions and ratings not presented, kinds the ECB never
  publishes; the quality cases, about quotes, too.
- **`meridian plugin migrate`** (to_0_33_0, to_0_33_1): e2e/reader.py's
  SubjectRefs are `meridian.SubjectRef` (ruling 599), and convert.py's.
- **The pins:** open-meridian 0.33.1 and plugin-python:0.33.1 by tag and
  digest; core v28's runtime and harness at `8def82a` (chart 0.1.313) by
  digest; `meridian` 0.1.52 in check.yaml (was 0.1.51).
- The README's "not released yet" is gone.

## 0.2.0

Stage 1 of the ECB's data plugin, on open-meridian 0.32.3 (contract v27).

- **The euro short-term rate as rates**, a second dataset (`ecb_estr`), read
  from the ECB's Data Portal (the `EST` dataflow) and recorded through the
  SDK's rates helpers: €STR as a fixing with its volume, transactions and
  25th and 75th percentiles, its 1-week, 1-month, 3-month, 6-month and
  12-month compounded averages as averages (per cent, actual/360, simple),
  and its compounded index as an index level (1 October 2019 = 100, its
  convention €STR's: actual/360, simple). Each is
  about the platform's seeded `ecb:` record, resolved by its symbol at the
  ECB, never minted.
- **Pushed when published**, at 08:00 CET the next TARGET business day,
  with its published time; **a revision** by 09:00 recorded as the same
  row's next version; **the history** from 1 October 2019 backfilled once;
  **any past day** pulled on a want; every answer kept as received.
- **The pages and tools** list €STR beside the reference rates: a second
  source on Connection, a second dataset with its lag on Datasets, and the
  seven records with their instruments under Records.
- **The data suite's rates cases** presented on €STR (`a-rate-fixing`,
  `a-same-day-revision`, `an-index-level`); the curve cases, the stream's
  liveness (presented from 0.6.2, on each answered poll) and the lake query
  (about trades from v27) not presented, with why; the feed delay not
  presented until contract v28 (ruling 518).
- **The pins:** open-meridian 0.32.3 and its base image, core a5da59a's
  runtime and harness for the e2e, meridian 0.1.51 for the check. `ecb_fx`
  is unchanged.

## 0.1.0

The first version: stage 0 of the ECB's data plugin, on open-meridian 0.31.0
(contract v26).

- **The ECB's euro foreign exchange reference rates as prices**, one dataset
  (`ecb_fx`): each TARGET business day's rates pushed when the ECB publishes
  them, any past day pulled on a want, each rate the price of the euro's
  cash instrument in the other currency, never inverted.
- **TARGET's calendar read** for the next rates expected and the days the
  ECB publishes nothing on.
- **Raw answers kept from the first day**, in the storage the deployment
  grants.
- **The data role's pages**, Connection (with Sources) and Datasets (with Lag
  and Records), each a read tool on the deployment's MCP.
- **The data suite passes**, stage 0's cases presented.
