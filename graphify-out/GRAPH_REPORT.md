# Graph Report - MC-Backend  (2026-12-23)

## Corpus Check
- 209 files · ~53,877 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 4, .toml 1, .typed 1)

## Summary
- 2759 nodes · 5561 edges · 163 communities (101 shown, 62 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 564 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ec62802a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- creation/service.py
- MetaCredentials
- access.py
- OrdersRepository
- maria_cacau_backend/data_source/__init__.py
- publish
- maria_cacau_backend/utils/__init__.py
- _SheetsViewModel
- mapper.py
- BackendServer
- properties
- GoogleSheetsDataSource
- address/repository.py
- DeliveriesSummary
- DataSourceSpy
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
- test_server.py
- .send
- MetaRepository
- SheetBuilder
- get
- ViaCepResponse
- _row
- ViaCepRepository
- BackendError
- address/service.py
- fake_viacep_get
- payload.py
- TestBuildUserData
- request/example.json
- .to_model
- _product
- conftest.py
- validator.py
- parametrize
- address/test_repository.py
- payments/service.py
- pytest
- orders/test_service.py
- test_openapi.py
- _FakeWorksheet
- test_utils.py
- MockDataSource
- Reader
- maria_cacau_backend/testing/__init__.py
- SheetNormalizer
- _sheets.py
- current_api_usage
- orders/service.py
- test_address.py
- data_source/errors/_errors.py
- validation.py
- SheetSpy
- _utils.py
- conversion/service.py
- ViaCepGetSpy
- _handler.py
- build_event
- FakeReply
- test_viacep.py
- NewOrder
- test_sheet_mapper.py
- TestOrderMapperDelivery
- FakeSheet
- properties
- parametrize
- TestNormalizePhone
- CallSpy
- properties
- validate
- payments/test_repository.py
- sheet/orders.py
- _meta_orders.py
- test_access.py
- frozen_datetime
- main
- TestMetaRouteDelete
- TestGuardStorageContexts
- TestConversionErrors
- payments/test_service.py
- TestOrderMapperFinancial
- .test_authentication_failures
- properties
- _Fields
- to_datetime
- test_text.py
- test_dates.py
- FakeResponse
- properties
- _google_sheets.py
- _run
- generator.py
- properties
- name
- ObserverSpy
- FakeClient
- properties
- DataSourceStub
- errors/test_mapper.py
- _viewmodel.py
- type
- creation/response/schema.json
- translate
- properties
- TestSpecErrors
- test_numbers.py
- TestHTTPResponseJson
- TestSpecRoutes
- TestRuntimeConfiguredByServer
- shared/events.py
- .test_only_2xx_is_success
- codeql-config.yml
- creation/response/example.json

## God Nodes (most connected - your core abstractions)
1. `ViaCepGetSpy` - 60 edges
2. `SheetBuilder` - 46 edges
3. `SheetSpy` - 44 edges
4. `GoogleSheetsDataSource` - 42 edges
5. `_row()` - 41 edges
6. `MetaRepository` - 40 edges
7. `CallSpy` - 40 edges
8. `ViaCepResponse` - 40 edges
9. `MockDataSource` - 38 edges
10. `_SheetsViewModel` - 37 edges

## Surprising Connections (you probably didn't know these)
- `get_address()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/address/test_route.py → src/maria_cacau_backend/_http.py
- `post_auth()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/auth/test_route.py → src/maria_cacau_backend/_http.py
- `get()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/orders/test_route.py → src/maria_cacau_backend/_http.py
- `delete_sheet()` --calls--> `HTTPRequest`  [INFERRED]
  tests/test_server.py → src/maria_cacau_backend/_http.py
- `TestRuntimeConfiguredByServer` --uses--> `AppEvent`  [INFERRED]
  tests/test_runtime.py → src/maria_cacau_backend/_runtime.py

## Import Cycles
- 2-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/__init__.py`
- 3-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/__init__.py`
- 4-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/_order_row.py -> src/maria_cacau_backend/data_source/__init__.py`

## Communities (163 total, 62 thin omitted)

### Community 0 - "creation/service.py"
Cohesion: 0.08
Nodes (14): CreationError, InvalidOrderError, PendingNotFoundError, PendingOrderError, CreationEvent, FieldError, _path(), PendingOrders (+6 more)

### Community 1 - "MetaCredentials"
Cohesion: 0.06
Nodes (10): connect_meta(), disconnect_meta(), _is_filled(), MetaService, MetaCredentials, MetaSession, TestMetaRoutePut, TestMetaServiceConnect (+2 more)

### Community 2 - "access.py"
Cohesion: 0.16
Nodes (4): credentials(), _from_keychain(), SheetAccessError, _write_certificate()

### Community 4 - "maria_cacau_backend/data_source/__init__.py"
Cohesion: 0.17
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 5 - "publish"
Cohesion: 0.05
Nodes (44): needs, permissions, uses, with, release-type, jobs, api-docs, publish (+36 more)

### Community 6 - "maria_cacau_backend/utils/__init__.py"
Cohesion: 0.16
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 7 - "_SheetsViewModel"
Cohesion: 0.09
Nodes (5): OrderNotFoundError, SheetColumnNotFoundError, update_cell(), normalize_order_number(), _SheetsViewModel

### Community 8 - "mapper.py"
Cohesion: 0.18
Nodes (12): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+4 more)

### Community 9 - "BackendServer"
Cohesion: 0.09
Nodes (14): HTTPRequest, HTTPResponse, BackendServer, list_orders(), connect(), disconnect(), send_conversion(), sheet() (+6 more)

### Community 10 - "properties"
Cohesion: 0.06
Nodes (31): additionalProperties, type, type, type, description, type, type, properties (+23 more)

### Community 11 - "GoogleSheetsDataSource"
Cohesion: 0.06
Nodes (12): GoogleSheetsDataSource, ClientFactorySpies, no_prewarm(), numbers(), source(), spies(), TestCreateClient, TestFetch (+4 more)

### Community 12 - "address/repository.py"
Cohesion: 0.29
Nodes (4): AddressError, ZipLookupUnavailableError, ZipNotFoundError, _get()

### Community 13 - "DeliveriesSummary"
Cohesion: 0.08
Nodes (11): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, TestDeliveriesRepository, _service() (+3 more)

### Community 14 - "DataSourceSpy"
Cohesion: 0.06
Nodes (10): connect(), disconnect(), AuthService, remove_sheet(), select_sheet(), SheetService, DataSourceSpy, source() (+2 more)

### Community 15 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 16 - "pipeline"
Cohesion: 0.08
Nodes (26): if, permissions, uses, jobs, actions-flow-diff, pipeline, name, on (+18 more)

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
Cohesion: 0.18
Nodes (9): CI, Como rodar, Dependências, Estrutura, MC-Backend, Conta e chave, Criar outra planilha, Planilha de teste (+1 more)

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

### Community 43 - "test_server.py"
Cohesion: 0.07
Nodes (6): delete_sheet(), server(), TestBackendServerEnvironment, TestBackendServerErrors, TestBackendServerUsageLog, UsageService

### Community 45 - "MetaRepository"
Cohesion: 0.06
Nodes (13): MetaRepository, configure(), post(), TestMetaRepositoryCredentials, TestMetaRepositoryErrors, TestMetaRepositoryPostChoice, fake_post(), real_post() (+5 more)

### Community 46 - "SheetBuilder"
Cohesion: 0.06
Nodes (6): grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model(), SheetBuilder

### Community 47 - "get"
Cohesion: 0.15
Nodes (4): get(), Row, TestOrdersRoute, TestOrdersSubfeatureRoutes

### Community 48 - "ViaCepResponse"
Cohesion: 0.10
Nodes (5): get_address(), TestAddressRouteState, TestAddressRouteSuccess, install_viacep_spy(), ViaCepResponse

### Community 49 - "_row"
Cohesion: 0.13
Nodes (3): _products(), _row(), TestOrderMapperOptionalFields

### Community 50 - "ViaCepRepository"
Cohesion: 0.12
Nodes (5): ViaCepRepository, city_body(), TestViaCepRepositoryCall, TestViaCepRepositoryResponse, TestViaCepRepositoryUnavailable

### Community 51 - "BackendError"
Cohesion: 0.20
Nodes (5): BackendError, generic_mapper(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 52 - "address/service.py"
Cohesion: 0.12
Nodes (8): InvalidZipError, ZipAddress, get_address(), AddressMapper, AddressService, _text(), TestAddressMapper, TestAddressServiceAddress

### Community 53 - "fake_viacep_get"
Cohesion: 0.12
Nodes (5): fail_next_viacep_get(), fake_viacep_get(), _FakeResponse, viacep_response(), TestFakeViaCepGet

### Community 54 - "payload.py"
Cohesion: 0.10
Nodes (4): event_id_from_order_number(), event_time_from_payment_date(), TestEventId, TestEventTime

### Community 55 - "TestBuildUserData"
Cohesion: 0.12
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 56 - "request/example.json"
Cohesion: 0.05
Nodes (42): city, complement, neighborhood, number, state, street, zip, customer (+34 more)

### Community 59 - "conftest.py"
Cohesion: 0.13
Nodes (8): reset_meta_post(), isolated_state(), meta_events(), meta_fault(), no_network(), observer(), _reset_doubles(), viacep()

### Community 60 - "validator.py"
Cohesion: 0.16
Nodes (14): _address(), _cents(), _customer(), _customization(), _delivery(), _money(), parse_order(), _payments() (+6 more)

### Community 62 - "address/test_repository.py"
Cohesion: 0.14
Nodes (3): _AdapterSpy, real_response(), TestViaCepRepositoryTransport

### Community 63 - "payments/service.py"
Cohesion: 0.14
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 64 - "pytest"
Cohesion: 0.07
Nodes (8): HTTPMethod, AppEvent, Environment, _NoOpObserver, Observer, _Runtime, BackendEvent, TestRuntime

### Community 65 - "orders/test_service.py"
Cohesion: 0.18
Nodes (5): _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 66 - "test_openapi.py"
Cohesion: 0.33
Nodes (5): all_subclasses(), error_classes(), flask_routes(), spec(), spec_routes()

### Community 67 - "_FakeWorksheet"
Cohesion: 0.08
Nodes (10): raise_pending(), _display(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, walk(), _money(), _trim() (+2 more)

### Community 68 - "test_utils.py"
Cohesion: 0.11
Nodes (4): TestDateRange, TestNormalizeDate, TestToDatetime, TestToRanges

### Community 69 - "MockDataSource"
Cohesion: 0.13
Nodes (4): TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), MockDataSource

### Community 70 - "Reader"
Cohesion: 0.15
Nodes (4): api_error(), Reader, TestHandleApi, read()

### Community 71 - "maria_cacau_backend/testing/__init__.py"
Cohesion: 0.12
Nodes (9): fail_next_connect(), fail_next_read(), fail_next_write(), raise_pending_connect(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse (+1 more)

### Community 74 - "current_api_usage"
Cohesion: 0.08
Nodes (11): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking(), FakeHttpClient, fresh_context(), TestApiUsageLifecycle (+3 more)

### Community 75 - "orders/service.py"
Cohesion: 0.14
Nodes (5): check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService

### Community 76 - "test_address.py"
Cohesion: 0.13
Nodes (3): TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 77 - "data_source/errors/_errors.py"
Cohesion: 0.11
Nodes (16): CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, InvalidDateFormatError (+8 more)

### Community 78 - "validation.py"
Cohesion: 0.18
Nodes (14): ConversionError, MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, NoContactError, NoPaymentDateError, OrderIgnoredError (+6 more)

### Community 79 - "SheetSpy"
Cohesion: 0.08
Nodes (11): ConversionService, meta_error_response(), configured(), logged(), order(), sheet(), shop_clock(), TestConversionServiceAlreadySent (+3 more)

### Community 80 - "_utils.py"
Cohesion: 0.13
Nodes (8): _is_valid_date(), date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 81 - "conversion/service.py"
Cohesion: 0.09
Nodes (6): ConversionEvent, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 82 - "ViaCepGetSpy"
Cohesion: 0.13
Nodes (3): TestAddressRouteErrors, TestAddressServiceZip, ViaCepGetSpy

### Community 83 - "_handler.py"
Cohesion: 0.19
Nodes (9): ApiQuotaExceededError, ApiUnexpectedResponseError, NetworkTimeoutError, NetworkUnavailableError, SheetAccessDeniedError, SheetNotFoundError, TokenExpiredError, handle_api() (+1 more)

### Community 85 - "FakeReply"
Cohesion: 0.17
Nodes (4): FakeReply, FakeSession, TestSheetOpeningFailures, use_sheet()

### Community 86 - "test_viacep.py"
Cohesion: 0.20
Nodes (4): reset_viacep_get(), _BadBody, clean_faults(), TestResetViaCepGet

### Community 87 - "NewOrder"
Cohesion: 0.20
Nodes (11): _buyer_values(), _Columns, _delivery_values(), _financial_values(), _flag(), _Formula, _formulas(), order_cells() (+3 more)

### Community 88 - "test_sheet_mapper.py"
Cohesion: 0.10
Nodes (3): TestSheetCols, TestSheetConstants, TestSlotColumns

### Community 90 - "FakeSheet"
Cohesion: 0.14
Nodes (5): FakeSheet, FakeTab, TestDifferences, TestFill, fill()

### Community 91 - "properties"
Cohesion: 0.11
Nodes (19): minimum, type, properties, type, description, type, discount, pay_on_pickup (+11 more)

### Community 94 - "CallSpy"
Cohesion: 0.11
Nodes (3): post_auth(), TestAuthRoute, CallSpy

### Community 95 - "properties"
Cohesion: 0.11
Nodes (17): type, description, required, type, minItems, type, properties, customization (+9 more)

### Community 96 - "validate"
Cohesion: 0.07
Nodes (8): validate(), TestValidateContact, TestValidateIgnored, TestValidateShopTimezone, TestValidateTotal, TestValidateWindow, days_ago(), sheet_order()

### Community 98 - "sheet/orders.py"
Cohesion: 0.18
Nodes (5): column(), TestOrders, _extra(), grid(), table()

### Community 99 - "_meta_orders.py"
Cohesion: 0.24
Nodes (9): rows(), _meta_order(), meta_rows(), _orders(), _paid(), _Item, _money(), _Order (+1 more)

### Community 100 - "test_access.py"
Cohesion: 0.23
Nodes (4): empty_keychain(), encoded(), TestConnect, TestCredentials

### Community 101 - "frozen_datetime"
Cohesion: 0.15
Nodes (3): frozen_datetime(), _load_at(), test_seven_days_old_order_is_still_valid_after_midnight()

### Community 102 - "main"
Cohesion: 0.16
Nodes (6): sheets(), TestCertificate, TestFillAndCheck, TestTable, sheet_ids(), main()

### Community 106 - "payments/test_service.py"
Cohesion: 0.18
Nodes (3): _service(), TestPaymentsMapper, TestPaymentsServicePendent

### Community 109 - "properties"
Cohesion: 0.12
Nodes (16): description, type, properties, required, type, description, type, description (+8 more)

### Community 135 - "properties"
Cohesion: 0.13
Nodes (15): properties, type, type, type, type, city, complement, neighborhood (+7 more)

### Community 136 - "_google_sheets.py"
Cohesion: 0.20
Nodes (3): _create_client(), track_api_usage(), create_sheets_client()

### Community 137 - "_run"
Cohesion: 0.33
Nodes (3): connect(), open_sheet(), _run()

### Community 139 - "properties"
Cohesion: 0.16
Nodes (14): properties, required, type, items, description, minimum, type, items (+6 more)

### Community 140 - "name"
Cohesion: 0.15
Nodes (13): description, type, minLength, type, gender, name, receiver, recipient (+5 more)

### Community 143 - "properties"
Cohesion: 0.18
Nodes (11): description, type, properties, required, type, type, type, address (+3 more)

### Community 144 - "DataSourceStub"
Cohesion: 0.22
Nodes (3): ready_data_source(), TestOrdersNotReady, DataSourceStub

### Community 149 - "_viewmodel.py"
Cohesion: 0.36
Nodes (6): TooManyReplacementsError, _delete_marker(), _marker_id(), _next_order_number(), _next_replacement_number(), _parse_number()

### Community 150 - "type"
Cohesion: 0.20
Nodes (10): format, type, properties, type, date, event, type, description (+2 more)

### Community 151 - "creation/response/schema.json"
Cohesion: 0.20
Nodes (9): description, description, type, properties, number, required, $schema, title (+1 more)

### Community 153 - "properties"
Cohesion: 0.22
Nodes (9): type, type, properties, type, type, box_art, box_name, label_name (+1 more)

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau-backend`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1195 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **62 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `_SheetsViewModel` connect `_SheetsViewModel` to `pytest`, `maria_cacau_backend/data_source/__init__.py`, `_google_sheets.py`, `GoogleSheetsDataSource`, `data_source/errors/_errors.py`, `SheetBuilder`, `_viewmodel.py`, `FakeReply`, `NewOrder`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `ViaCepGetSpy` (e.g. with `viacep()` and `TestViaCepRepositoryCall`) actually correct?**
  _`ViaCepGetSpy` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau-backend` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `creation/service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08156028368794327 - nodes in this community are weakly interconnected._
- **Why does `ViaCepGetSpy` connect `ViaCepGetSpy` to `test_server.py`, `ViaCepResponse`, `ViaCepRepository`, `address/service.py`, `conftest.py`, `address/test_repository.py`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SheetBuilder` (e.g. with `TestFetch` and `TestFetch`) actually correct?**
  _`SheetBuilder` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `MetaCredentials` be split into smaller, more focused modules?**
  _Cohesion score 0.05563093622795115 - nodes in this community are weakly interconnected._