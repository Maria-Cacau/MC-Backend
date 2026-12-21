# Graph Report - MC-Backend  (2026-12-21)

## Corpus Check
- 104 files · ~13,886 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .toml 1, .typed 1)

## Summary
- 953 nodes · 1716 edges · 45 communities (40 shown, 5 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 95 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `77427318`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _handler.py
- conversion/service.py
- testing/__init__.py
- orders/service.py
- data_source/__init__.py
- publish
- utils/__init__.py
- _SheetsViewModel
- mapper.py
- _server.py
- properties
- _google_sheets.py
- address/service.py
- deliveries/service.py
- auth/route.py
- deliveries/response/schema.json
- pipeline
- standardize
- DataSourceProtocol
- bump
- user_data
- recheck
- list/schema.json
- payments/response/schema.json
- address/response/example.json
- policies
- item/example.json
- address
- financial
- pull_request_template.md
- customer
- delivery
- receiver
- MC-Backend
- rules
- customization
- item/schema.json
- deliveries/response/example.json
- list/example.json
- payments/response/example.json
- test_import.py
- meta
- maria-cacau-backend

## God Nodes (most connected - your core abstractions)
1. `DataSourceError` - 29 edges
2. `_SheetsViewModel` - 28 edges
3. `SheetCols` - 21 edges
4. `_SheetsGuard` - 19 edges
5. `PaymentCols` - 18 edges
6. `OrderMapper` - 16 edges
7. `GoogleSheetsDataSource` - 14 edges
8. `handle_api()` - 14 edges
9. `Environment` - 13 edges
10. `DataSourceProtocol` - 13 edges

## Surprising Connections (you probably didn't know these)
- `_create_client()` --uses--> `Environment`  [INFERRED]
  src/maria_cacau_backend/data_source/_google_sheets.py → src/maria_cacau_backend/_runtime.py
- `_get()` --uses--> `Environment`  [INFERRED]
  src/maria_cacau_backend/features/address/repository.py → src/maria_cacau_backend/_runtime.py
- `_post()` --uses--> `Environment`  [INFERRED]
  src/maria_cacau_backend/features/orders/subfeatures/conversion/meta/repository.py → src/maria_cacau_backend/_runtime.py
- `_SheetsViewModel` --uses--> `AppEvent`  [INFERRED]
  src/maria_cacau_backend/data_source/_viewmodel.py → src/maria_cacau_backend/_runtime.py
- `SheetNormalizer` --uses--> `PaymentCols`  [INFERRED]
  src/maria_cacau_backend/data_source/_normalizer.py → src/maria_cacau_backend/data_source/sheet_mapper.py

## Import Cycles
- 2-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/__init__.py`
- 3-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/__init__.py`

## Communities (45 total, 5 thin omitted)

### Community 0 - "_handler.py"
Cohesion: 0.06
Nodes (34): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+26 more)

### Community 1 - "conversion/service.py"
Cohesion: 0.06
Nodes (23): connect_meta(), disconnect_meta(), _is_filled(), MetaService, MetaCredentials, MetaSession, ConversionError, MetaAuthError (+15 more)

### Community 2 - "testing/__init__.py"
Cohesion: 0.05
Nodes (21): fail_next_connect(), fail_next_read(), raise_pending(), raise_pending_connect(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse (+13 more)

### Community 3 - "orders/service.py"
Cohesion: 0.05
Nodes (13): OrderNotFoundError, OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService, put_conversion() (+5 more)

### Community 4 - "data_source/__init__.py"
Cohesion: 0.09
Nodes (17): PaymentCols, ProductCols, SheetCols, SheetTabs, ApiUsage, current_api_usage(), start_api_usage(), rows() (+9 more)

### Community 5 - "publish"
Cohesion: 0.05
Nodes (44): needs, permissions, uses, with, release-type, jobs, api-docs, publish (+36 more)

### Community 6 - "utils/__init__.py"
Cohesion: 0.10
Nodes (12): build_user_data(), _hash(), build_event(), event_id_from_order_number(), event_time_from_payment_date(), normalize_zip(), split_city_state(), state_from_zip() (+4 more)

### Community 7 - "_SheetsViewModel"
Cohesion: 0.10
Nodes (6): SheetColumnNotFoundError, normalize_header(), normalize_order_number(), to_dicts(), to_ranges(), _SheetsViewModel

### Community 8 - "mapper.py"
Cohesion: 0.15
Nodes (12): MapperEvent, OrderMapper, Address, Customer, Customization, Delivery, Event, Financial (+4 more)

### Community 9 - "_server.py"
Cohesion: 0.11
Nodes (12): HTTPMethod, HTTPRequest, HTTPResponse, AppEvent, Environment, _NoOpObserver, Observer, _Runtime (+4 more)

### Community 10 - "properties"
Cohesion: 0.06
Nodes (31): additionalProperties, type, type, type, description, type, type, properties (+23 more)

### Community 11 - "_google_sheets.py"
Cohesion: 0.09
Nodes (5): _create_client(), GoogleSheetsDataSource, SheetNormalizer, track_api_usage(), date_range()

### Community 12 - "address/service.py"
Cohesion: 0.14
Nodes (11): AddressError, InvalidZipError, ZipLookupUnavailableError, ZipNotFoundError, ZipAddress, _get(), ViaCepRepository, get_address() (+3 more)

### Community 13 - "deliveries/service.py"
Cohesion: 0.13
Nodes (6): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService

### Community 14 - "auth/route.py"
Cohesion: 0.10
Nodes (6): connect(), disconnect(), AuthService, remove_sheet(), select_sheet(), SheetService

### Community 15 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 16 - "pipeline"
Cohesion: 0.09
Nodes (22): jobs, pipeline, name, on, pull_request, permissions, actions, contents (+14 more)

### Community 17 - "standardize"
Cohesion: 0.09
Nodes (21): jobs, standardize, name, on, pull_request, push, workflow_dispatch, permissions (+13 more)

### Community 19 - "bump"
Cohesion: 0.10
Nodes (19): default, description, options, type, permissions, secrets, uses, with (+11 more)

### Community 20 - "user_data"
Cohesion: 0.11
Nodes (17): action_source, custom_data, currency, value, event_id, event_name, event_time, $schema (+9 more)

### Community 21 - "recheck"
Cohesion: 0.13
Nodes (14): jobs, recheck, name, on, pull_request, permissions, actions, pull-requests (+6 more)

### Community 22 - "list/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 23 - "payments/response/schema.json"
Cohesion: 0.14
Nodes (13): description, $ref, items, type, properties, orders, total, required (+5 more)

### Community 24 - "address/response/example.json"
Cohesion: 0.15
Nodes (12): area_code, city, complement, ibge_code, neighborhood, region, $schema, state (+4 more)

### Community 25 - "policies"
Cohesion: 0.20
Nodes (9): policies, actions/*, Kings-Platform/*, Maria-Cacau/*, rules, self-repository, unpinned-uses, disable (+1 more)

### Community 26 - "item/example.json"
Cohesion: 0.25
Nodes (7): number, products, products_note, $schema, source, status, tiny_code

### Community 27 - "address"
Cohesion: 0.25
Nodes (8): city, complement, neighborhood, number, state, street, zip, address

### Community 28 - "financial"
Cohesion: 0.25
Nodes (8): financial, amount_pendent, discount, pay_on_pickup, payments, shipping, subtotal, total

### Community 29 - "pull_request_template.md"
Cohesion: 0.29
Nodes (6): Ajustes feitos, Como testar, Evidências, Infos, Notas para o review, Overview

### Community 30 - "customer"
Cohesion: 0.33
Nodes (6): customer, cpf, email, name, phone, relationship

### Community 31 - "delivery"
Cohesion: 0.33
Nodes (6): delivery, date, factory_notes, motoboy_info, receiver_name, type

### Community 32 - "receiver"
Cohesion: 0.33
Nodes (6): date, type, receiver, event, gender, name

### Community 33 - "MC-Backend"
Cohesion: 0.40
Nodes (4): CI, Como rodar, Estrutura, MC-Backend

### Community 34 - "rules"
Cohesion: 0.40
Nodes (4): extends, rules, info-license, no-server-example.com

### Community 35 - "customization"
Cohesion: 0.40
Nodes (5): customization, box_art, box_name, label_name, label_theme

### Community 36 - "item/schema.json"
Cohesion: 0.40
Nodes (4): description, $ref, $schema, title

### Community 37 - "deliveries/response/example.json"
Cohesion: 0.40
Nodes (4): deliveries, $schema, total, unique

### Community 38 - "list/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 39 - "payments/response/example.json"
Cohesion: 0.50
Nodes (3): orders, $schema, total

### Community 41 - "meta"
Cohesion: 0.67
Nodes (3): meta, sent_at, status

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau-backend`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 427 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_SheetsViewModel` connect `_SheetsViewModel` to `_handler.py`, `orders/service.py`, `data_source/__init__.py`, `_server.py`, `_google_sheets.py`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `_SheetsViewModel` (e.g. with `OrderNotFoundError` and `SheetColumnNotFoundError`) actually correct?**
  _`_SheetsViewModel` has 7 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau-backend` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `_handler.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0608250526949714 - nodes in this community are weakly interconnected._
- **Why does `SheetCols` connect `data_source/__init__.py` to `_handler.py`, `conversion/service.py`, `orders/service.py`, `utils/__init__.py`, `_SheetsViewModel`, `mapper.py`, `deliveries/service.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `SheetCols` (e.g. with `_SheetsViewModel` and `_orders()`) actually correct?**
  _`SheetCols` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `conversion/service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06467661691542288 - nodes in this community are weakly interconnected._