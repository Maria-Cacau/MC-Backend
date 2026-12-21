# Graph Report - MC-Backend  (2026-12-21)

## Corpus Check
- 178 files · ~44,950 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .toml 1, .typed 1)

## Summary
- 2285 nodes · 4642 edges · 136 communities (79 shown, 57 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 506 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `186099fd`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _handler.py
- MetaCredentials
- _sheets.py
- OrdersRepository
- SheetCols
- publish
- maria_cacau_backend/utils/__init__.py
- _SheetsViewModel
- mapper.py
- BackendServer
- properties
- TestIsReady
- address/test_repository.py
- DeliveriesSummary
- DataSourceSpy
- deliveries/response/schema.json
- pipeline
- standardize
- maria_cacau_backend/data_source/__init__.py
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
- pytest
- flask
- MetaRepository
- SheetBuilder
- CallSpy
- ViaCepGetSpy
- _row
- ViaCepRepository
- _server.py
- address/service.py
- fake_viacep_get
- payload.py
- TestBuildUserData
- delete_sheet
- TestOrderMapperProductsNote
- _product
- conftest.py
- .to_model
- parametrize
- TestViaCepRepositoryTransport
- PaymentsRepository
- _runtime.py
- orders/test_service.py
- test_openapi.py
- _FakeWorksheet
- test_utils.py
- MockDataSource
- Reader
- maria_cacau_backend/testing/__init__.py
- SheetNormalizer
- ObserverSpy
- current_api_usage
- orders/service.py
- test_address.py
- data_source/errors/_errors.py
- validate
- conversion/test_service.py
- _utils.py
- SheetSpy
- test_google_sheets.py
- _google_sheets.py
- build_event
- FakeReply
- sheet/route.py
- conversion/service.py
- test_sheet_mapper.py
- TestOrderMapperDelivery
- TestSheetRoute
- GoogleSheetsDataSource
- deliveries/test_repository.py
- TestNormalizePhone
- TestAuthRoute
- _faults.py
- sheet_order
- payments/test_repository.py
- datetime
- _meta_orders.py
- payments/test_service.py
- frozen_datetime
- test_viacep.py
- test_http.py
- TestGuardStorageContexts
- maria_cacau_backend_features_orders_subfeatures_conversion
- shared/test_mapper.py
- to_datetime
- .test_authentication_failures
- TestOrderMapperFinancial
- TestSheetConstants
- normalize_decimal
- test_text.py
- TestToDatetime
- test_handler.py

## God Nodes (most connected - your core abstractions)
1. `ViaCepGetSpy` - 60 edges
2. `SheetBuilder` - 46 edges
3. `SheetSpy` - 44 edges
4. `_row()` - 41 edges
5. `MetaRepository` - 40 edges
6. `CallSpy` - 40 edges
7. `ViaCepResponse` - 40 edges
8. `GoogleSheetsDataSource` - 38 edges
9. `MockDataSource` - 38 edges
10. `view_model()` - 35 edges

## Surprising Connections (you probably didn't know these)
- `get_address()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/address/test_route.py → src/maria_cacau_backend/_http.py
- `post_auth()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/auth/test_route.py → src/maria_cacau_backend/_http.py
- `get()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/orders/test_route.py → src/maria_cacau_backend/_http.py
- `delete_sheet()` --calls--> `HTTPRequest`  [INFERRED]
  tests/test_server.py → src/maria_cacau_backend/_http.py
- `TestRuntime` --uses--> `AppEvent`  [INFERRED]
  tests/test_runtime.py → src/maria_cacau_backend/_runtime.py

## Import Cycles
- 2-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/__init__.py`
- 3-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/__init__.py`

## Communities (136 total, 57 thin omitted)

### Community 0 - "_handler.py"
Cohesion: 0.16
Nodes (10): ApiQuotaExceededError, ApiUnexpectedResponseError, NetworkTimeoutError, NetworkUnavailableError, SheetAccessDeniedError, SheetNotFoundError, TokenExpiredError, handle_api() (+2 more)

### Community 1 - "MetaCredentials"
Cohesion: 0.05
Nodes (11): CredentialsFormatError, connect_meta(), disconnect_meta(), _is_filled(), MetaService, MetaCredentials, MetaSession, TestMetaRoutePut (+3 more)

### Community 2 - "_sheets.py"
Cohesion: 0.19
Nodes (4): raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet

### Community 4 - "SheetCols"
Cohesion: 0.15
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 5 - "publish"
Cohesion: 0.05
Nodes (44): needs, permissions, uses, with, release-type, jobs, api-docs, publish (+36 more)

### Community 6 - "maria_cacau_backend/utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 8 - "mapper.py"
Cohesion: 0.26
Nodes (11): Address, Customer, Customization, Delivery, Event, Financial, Meta, Order (+3 more)

### Community 9 - "BackendServer"
Cohesion: 0.08
Nodes (15): HTTPMethod, HTTPRequest, HTTPResponse, BackendServer, list_orders(), connect(), disconnect(), send_conversion() (+7 more)

### Community 10 - "properties"
Cohesion: 0.06
Nodes (31): additionalProperties, type, type, type, description, type, type, properties (+23 more)

### Community 12 - "address/test_repository.py"
Cohesion: 0.20
Nodes (3): AddressError, ZipLookupUnavailableError, _get()

### Community 13 - "DeliveriesSummary"
Cohesion: 0.10
Nodes (10): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, _service(), TestDeliveriesMapper (+2 more)

### Community 14 - "DataSourceSpy"
Cohesion: 0.09
Nodes (7): connect(), disconnect(), AuthService, DataSourceSpy, source(), TestAuthServiceConnect, TestAuthServiceDisconnect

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
Cohesion: 0.33
Nodes (5): extends, rules, info-license, no-server-example.com, operation-4xx-response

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

### Community 44 - "flask"
Cohesion: 0.17
Nodes (4): put_conversion(), get_payments_pendent(), PaymentsMapper, TestPaymentsMapper

### Community 45 - "MetaRepository"
Cohesion: 0.05
Nodes (15): MetaAuthError, MetaUnavailableError, MetaRepository, configure(), post(), TestMetaRepositoryCredentials, TestMetaRepositoryErrors, TestMetaRepositoryPostChoice (+7 more)

### Community 46 - "SheetBuilder"
Cohesion: 0.06
Nodes (6): grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model(), SheetBuilder

### Community 47 - "CallSpy"
Cohesion: 0.09
Nodes (8): get(), ready_data_source(), Row, TestOrdersNotReady, TestOrdersRoute, TestOrdersSubfeatureRoutes, CallSpy, DataSourceStub

### Community 48 - "ViaCepGetSpy"
Cohesion: 0.08
Nodes (8): TestViaCepRepositoryUnavailable, get_address(), TestAddressRouteErrors, TestAddressRouteState, TestAddressRouteSuccess, install_viacep_spy(), ViaCepGetSpy, ViaCepResponse

### Community 49 - "_row"
Cohesion: 0.09
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 50 - "ViaCepRepository"
Cohesion: 0.11
Nodes (5): ZipNotFoundError, ViaCepRepository, city_body(), TestViaCepRepositoryCall, TestViaCepRepositoryResponse

### Community 51 - "_server.py"
Cohesion: 0.09
Nodes (10): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), TestBackendErrorBody (+2 more)

### Community 52 - "address/service.py"
Cohesion: 0.11
Nodes (9): InvalidZipError, ZipAddress, get_address(), AddressMapper, AddressService, _text(), TestAddressMapper, TestAddressServiceAddress (+1 more)

### Community 53 - "fake_viacep_get"
Cohesion: 0.11
Nodes (5): fail_next_viacep_get(), fake_viacep_get(), _FakeResponse, viacep_response(), TestFakeViaCepGet

### Community 54 - "payload.py"
Cohesion: 0.10
Nodes (4): event_id_from_order_number(), event_time_from_payment_date(), TestEventId, TestEventTime

### Community 55 - "TestBuildUserData"
Cohesion: 0.12
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 56 - "delete_sheet"
Cohesion: 0.11
Nodes (3): delete_sheet(), TestBackendServerUsageLog, UsageService

### Community 59 - "conftest.py"
Cohesion: 0.14
Nodes (7): isolated_state(), meta_events(), meta_fault(), no_network(), observer(), _reset_doubles(), viacep()

### Community 62 - "TestViaCepRepositoryTransport"
Cohesion: 0.19
Nodes (3): _AdapterSpy, real_response(), TestViaCepRepositoryTransport

### Community 64 - "_runtime.py"
Cohesion: 0.16
Nodes (5): AppEvent, Environment, _NoOpObserver, Observer, _Runtime

### Community 65 - "orders/test_service.py"
Cohesion: 0.18
Nodes (5): _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 66 - "test_openapi.py"
Cohesion: 0.11
Nodes (8): all_subclasses(), error_classes(), flask_routes(), spec(), spec_error_examples(), spec_routes(), TestSpecErrors, TestSpecRoutes

### Community 67 - "_FakeWorksheet"
Cohesion: 0.15
Nodes (5): raise_pending(), _FakeWorksheet, _trim(), CountingWorksheet, FailingWriteWorksheet

### Community 68 - "test_utils.py"
Cohesion: 0.11
Nodes (4): TestDateRange, TestNormalizeDate, TestToDatetime, TestToRanges

### Community 69 - "MockDataSource"
Cohesion: 0.14
Nodes (4): TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), MockDataSource

### Community 71 - "maria_cacau_backend/testing/__init__.py"
Cohesion: 0.14
Nodes (7): _post(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, meta_error_response(), received_meta_events(), reset_meta_post()

### Community 73 - "ObserverSpy"
Cohesion: 0.15
Nodes (3): ObserverSpy, TestRuntime, TestRuntimeConfiguredByServer

### Community 74 - "current_api_usage"
Cohesion: 0.08
Nodes (12): ApiUsage, current_api_usage(), start_api_usage(), track_api_usage(), log_usage(), start_usage_tracking(), FakeHttpClient, fresh_context() (+4 more)

### Community 75 - "orders/service.py"
Cohesion: 0.20
Nodes (4): check_connection(), get_order(), get_orders(), OrdersMapper

### Community 76 - "test_address.py"
Cohesion: 0.13
Nodes (3): TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 77 - "data_source/errors/_errors.py"
Cohesion: 0.14
Nodes (15): CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, InvalidDateFormatError, InvalidDateRangeError (+7 more)

### Community 78 - "validate"
Cohesion: 0.18
Nodes (10): ConversionError, MetaNotConfiguredError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate() (+2 more)

### Community 79 - "conversion/test_service.py"
Cohesion: 0.09
Nodes (10): MetaRejectedError, ConversionService, configured(), logged(), order(), sheet(), shop_clock(), TestConversionServiceAlreadySent (+2 more)

### Community 80 - "_utils.py"
Cohesion: 0.13
Nodes (8): _is_valid_date(), date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 81 - "SheetSpy"
Cohesion: 0.09
Nodes (7): OrderNotFoundError, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark, SheetSpy

### Community 82 - "test_google_sheets.py"
Cohesion: 0.17
Nodes (5): ClientFactorySpies, no_prewarm(), source(), spies(), TestCreateClient

### Community 83 - "_google_sheets.py"
Cohesion: 0.18
Nodes (3): _create_client(), RecordingVM, TestPeriodWithSpaces

### Community 85 - "FakeReply"
Cohesion: 0.17
Nodes (4): FakeReply, FakeSession, TestSheetOpeningFailures, use_sheet()

### Community 86 - "sheet/route.py"
Cohesion: 0.27
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 91 - "GoogleSheetsDataSource"
Cohesion: 0.17
Nodes (4): GoogleSheetsDataSource, numbers(), TestFetch, TestUpdateOrder

### Community 95 - "_faults.py"
Cohesion: 0.29
Nodes (3): fail_next_connect(), fail_next_read(), reset_faults()

### Community 96 - "sheet_order"
Cohesion: 0.07
Nodes (7): TestValidateContact, TestValidateIgnored, TestValidateShopTimezone, TestValidateTotal, TestValidateWindow, days_ago(), sheet_order()

### Community 99 - "_meta_orders.py"
Cohesion: 0.24
Nodes (9): rows(), _meta_order(), meta_rows(), _orders(), _paid(), _Item, _money(), _Order (+1 more)

### Community 101 - "frozen_datetime"
Cohesion: 0.17
Nodes (3): frozen_datetime(), _load_at(), test_seven_days_old_order_is_still_valid_after_midnight()

### Community 102 - "test_viacep.py"
Cohesion: 0.20
Nodes (4): reset_viacep_get(), _BadBody, clean_faults(), TestResetViaCepGet

### Community 114 - "test_handler.py"
Cohesion: 0.18
Nodes (3): api_error(), FakeResponse, read()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau-backend`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 987 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **57 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GoogleSheetsDataSource` connect `GoogleSheetsDataSource` to `SheetNormalizer`, `TestIsReady`, `test_google_sheets.py`, `_google_sheets.py`, `FakeReply`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `ViaCepGetSpy` (e.g. with `viacep()` and `TestViaCepRepositoryCall`) actually correct?**
  _`ViaCepGetSpy` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau-backend` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MetaCredentials` be split into smaller, more focused modules?**
  _Cohesion score 0.05271629778672032 - nodes in this community are weakly interconnected._
- **Why does `_row()` connect `_row` to `SheetCols`, `shared/test_mapper.py`, `TestOrderMapperFinancial`, `TestOrderMapperDelivery`, `_product`, `TestOrderMapperProductsNote`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SheetBuilder` (e.g. with `TestFetch` and `TestFetch`) actually correct?**
  _`SheetBuilder` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `SheetCols` be split into smaller, more focused modules?**
  _Cohesion score 0.1471861471861472 - nodes in this community are weakly interconnected._