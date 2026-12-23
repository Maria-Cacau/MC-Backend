# Graph Report - MC-Backend  (2026-12-23)

## Corpus Check
- 194 files · ~48,283 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 4, .toml 1, .typed 1)

## Summary
- 2417 nodes · 4922 edges · 137 communities (87 shown, 50 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 525 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fd1c036d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _handler.py
- MetaCredentials
- access.py
- orders/service.py
- SheetCols
- publish
- maria_cacau_backend/utils/__init__.py
- _SheetsViewModel
- mapper.py
- test_connection_flow.py
- properties
- GoogleSheetsDataSource
- address/service.py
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
- .test_environment_reaches_the_repositories
- test_server.py
- PostSpy
- SheetBuilder
- CallSpy
- get_address
- _row
- ViaCepRepository
- _server.py
- ViaCepGetSpy
- fake_viacep_get
- payload.py
- TestBuildUserData
- ViaCepResponse
- ObserverSpy
- _product
- conftest.py
- .to_model
- parametrize
- address/test_repository.py
- payments/test_service.py
- _runtime.py
- orders/test_service.py
- test_openapi.py
- _FakeWorksheet
- test_utils.py
- MockDataSource
- Reader
- maria_cacau_backend/testing/__init__.py
- delete_sheet
- _google_sheets.py
- maria_cacau_backend/data_source/__init__.py
- conversion/service.py
- test_address.py
- data_source/errors/_errors.py
- test_http.py
- SheetSpy
- _utils.py
- OrderNotFoundError
- test_google_sheets.py
- test_sheet_failures.py
- build_event
- FakeReply
- test_viacep.py
- _service
- test_sheet_mapper.py
- TestOrderMapperDelivery
- FakeSheet
- TestToDatetime
- test_numbers.py
- TestNormalizePhone
- TestAuthRoute
- validate
- DeliveriesRepository
- grid
- codeql-config.yml
- test_access.py
- frozen_datetime
- main
- BackendServer
- TestGuardStorageContexts
- TestConversionErrors
- .test_authentication_failures
- to_datetime
- test_text.py
- pytest
- _run
- generator.py
- FakeClient
- MetaRepository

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
- `connect()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/meta/test_connection_flow.py → src/maria_cacau_backend/_http.py
- `send_conversion()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/meta/test_connection_flow.py → src/maria_cacau_backend/_http.py
- `get()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/orders/test_route.py → src/maria_cacau_backend/_http.py

## Import Cycles
- 2-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/__init__.py`
- 3-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/__init__.py`

## Communities (137 total, 50 thin omitted)

### Community 0 - "_handler.py"
Cohesion: 0.16
Nodes (10): ApiQuotaExceededError, ApiUnexpectedResponseError, NetworkTimeoutError, NetworkUnavailableError, SheetAccessDeniedError, SheetNotFoundError, TokenExpiredError, handle_api() (+2 more)

### Community 1 - "MetaCredentials"
Cohesion: 0.06
Nodes (10): connect_meta(), disconnect_meta(), _is_filled(), MetaService, MetaCredentials, MetaSession, TestMetaRoutePut, TestMetaServiceConnect (+2 more)

### Community 2 - "access.py"
Cohesion: 0.16
Nodes (4): credentials(), _from_keychain(), SheetAccessError, _write_certificate()

### Community 3 - "orders/service.py"
Cohesion: 0.10
Nodes (6): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService

### Community 4 - "SheetCols"
Cohesion: 0.11
Nodes (13): PaymentCols, ProductCols, SheetCols, SheetTabs, _meta_order(), meta_rows(), _orders(), _paid() (+5 more)

### Community 5 - "publish"
Cohesion: 0.05
Nodes (44): needs, permissions, uses, with, release-type, jobs, api-docs, publish (+36 more)

### Community 6 - "maria_cacau_backend/utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 7 - "_SheetsViewModel"
Cohesion: 0.13
Nodes (3): SheetColumnNotFoundError, normalize_order_number(), _SheetsViewModel

### Community 8 - "mapper.py"
Cohesion: 0.25
Nodes (11): Address, Customer, Customization, Delivery, Event, Financial, Meta, Order (+3 more)

### Community 9 - "test_connection_flow.py"
Cohesion: 0.13
Nodes (6): connect(), send_conversion(), sheet(), shop_clock(), TestMetaConnectionFlowWithoutSession, TestMetaConnectionFlowWithSession

### Community 10 - "properties"
Cohesion: 0.06
Nodes (31): additionalProperties, type, type, type, description, type, type, properties (+23 more)

### Community 11 - "GoogleSheetsDataSource"
Cohesion: 0.06
Nodes (9): GoogleSheetsDataSource, SheetNormalizer, numbers(), source(), TestFetch, TestIsReady, TestUpdateOrder, TestSheetNormalizer (+1 more)

### Community 12 - "address/service.py"
Cohesion: 0.15
Nodes (9): AddressError, InvalidZipError, ZipLookupUnavailableError, ZipNotFoundError, ZipAddress, get_address(), AddressMapper, _text() (+1 more)

### Community 13 - "DeliveriesSummary"
Cohesion: 0.19
Nodes (6): DeliveriesSummary, DeliveryTypeCount, get_deliveries(), DeliveriesMapper, DeliveriesService, TestDeliveriesMapper

### Community 14 - "DataSourceSpy"
Cohesion: 0.06
Nodes (11): connect(), disconnect(), AuthService, put_conversion(), remove_sheet(), select_sheet(), SheetService, DataSourceSpy (+3 more)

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

### Community 44 - "test_server.py"
Cohesion: 0.11
Nodes (3): ready_data_source(), TestOrdersNotReady, DataSourceStub

### Community 45 - "PostSpy"
Cohesion: 0.07
Nodes (10): configure(), post(), TestMetaRepositoryErrors, TestMetaRepositoryPostChoice, fake_post(), real_post(), TestMetaRepositorySendEvent, graph_error() (+2 more)

### Community 46 - "SheetBuilder"
Cohesion: 0.06
Nodes (6): grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model(), SheetBuilder

### Community 47 - "CallSpy"
Cohesion: 0.11
Nodes (6): get(), Row, TestOrdersRoute, TestOrdersSubfeatureRoutes, CallSpy, TestBackendServerBridge

### Community 48 - "get_address"
Cohesion: 0.12
Nodes (3): get_address(), TestAddressRouteErrors, TestAddressRouteSuccess

### Community 49 - "_row"
Cohesion: 0.08
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 50 - "ViaCepRepository"
Cohesion: 0.13
Nodes (5): ViaCepRepository, city_body(), TestViaCepRepositoryCall, TestViaCepRepositoryResponse, TestViaCepRepositoryUnavailable

### Community 51 - "_server.py"
Cohesion: 0.09
Nodes (10): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), TestBackendErrorBody (+2 more)

### Community 52 - "ViaCepGetSpy"
Cohesion: 0.13
Nodes (4): AddressService, TestAddressServiceAddress, TestAddressServiceZip, ViaCepGetSpy

### Community 53 - "fake_viacep_get"
Cohesion: 0.11
Nodes (5): fail_next_viacep_get(), fake_viacep_get(), _FakeResponse, viacep_response(), TestFakeViaCepGet

### Community 54 - "payload.py"
Cohesion: 0.10
Nodes (4): event_id_from_order_number(), event_time_from_payment_date(), TestEventId, TestEventTime

### Community 55 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 56 - "ViaCepResponse"
Cohesion: 0.16
Nodes (3): TestAddressRouteState, install_viacep_spy(), ViaCepResponse

### Community 57 - "ObserverSpy"
Cohesion: 0.09
Nodes (4): MapperEvent, _products(), TestOrderMapperProductsNote, ObserverSpy

### Community 58 - "_product"
Cohesion: 0.10
Nodes (3): _product(), TestOrderMapperFinancial, TestOrderMapperProducts

### Community 59 - "conftest.py"
Cohesion: 0.15
Nodes (5): meta_events(), meta_fault(), no_network(), observer(), viacep()

### Community 62 - "address/test_repository.py"
Cohesion: 0.14
Nodes (3): _AdapterSpy, real_response(), TestViaCepRepositoryTransport

### Community 63 - "payments/test_service.py"
Cohesion: 0.06
Nodes (9): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService, _frame(), TestPaymentsRepository, _service(), TestPaymentsMapper (+1 more)

### Community 64 - "_runtime.py"
Cohesion: 0.09
Nodes (7): _get(), AppEvent, Environment, _NoOpObserver, _Runtime, TestRuntime, TestRuntimeConfiguredByServer

### Community 65 - "orders/test_service.py"
Cohesion: 0.18
Nodes (5): _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 66 - "test_openapi.py"
Cohesion: 0.12
Nodes (8): all_subclasses(), error_classes(), flask_routes(), spec(), spec_error_examples(), spec_routes(), TestSpecErrors, TestSpecRoutes

### Community 67 - "_FakeWorksheet"
Cohesion: 0.11
Nodes (7): raise_pending(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim(), CountingWorksheet, FailingWriteWorksheet

### Community 68 - "test_utils.py"
Cohesion: 0.11
Nodes (4): TestDateRange, TestNormalizeDate, TestToDatetime, TestToRanges

### Community 69 - "MockDataSource"
Cohesion: 0.14
Nodes (4): TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), MockDataSource

### Community 70 - "Reader"
Cohesion: 0.11
Nodes (5): api_error(), FakeResponse, Reader, TestHandleApi, read()

### Community 71 - "maria_cacau_backend/testing/__init__.py"
Cohesion: 0.14
Nodes (8): fail_next_connect(), fail_next_read(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, meta_error_response(), received_meta_events(), reset_meta_post()

### Community 72 - "delete_sheet"
Cohesion: 0.19
Nodes (3): delete_sheet(), TestBackendServerUsageLog, UsageService

### Community 73 - "_google_sheets.py"
Cohesion: 0.15
Nodes (4): _create_client(), track_api_usage(), raise_pending_connect(), create_sheets_client()

### Community 74 - "maria_cacau_backend/data_source/__init__.py"
Cohesion: 0.08
Nodes (11): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking(), FakeHttpClient, fresh_context(), TestApiUsageLifecycle (+3 more)

### Community 76 - "test_address.py"
Cohesion: 0.13
Nodes (3): TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 77 - "data_source/errors/_errors.py"
Cohesion: 0.13
Nodes (15): CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, InvalidDateFormatError (+7 more)

### Community 79 - "SheetSpy"
Cohesion: 0.08
Nodes (11): ConversionService, configured(), logged(), order(), sheet(), shop_clock(), TestConversionServiceAlreadySent, TestConversionServiceMetaErrors (+3 more)

### Community 80 - "_utils.py"
Cohesion: 0.12
Nodes (8): _is_valid_date(), date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 81 - "OrderNotFoundError"
Cohesion: 0.11
Nodes (5): OrderNotFoundError, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 82 - "test_google_sheets.py"
Cohesion: 0.18
Nodes (4): ClientFactorySpies, no_prewarm(), spies(), TestCreateClient

### Community 85 - "FakeReply"
Cohesion: 0.17
Nodes (4): FakeReply, FakeSession, TestSheetOpeningFailures, use_sheet()

### Community 86 - "test_viacep.py"
Cohesion: 0.15
Nodes (7): reset_faults(), reset_viacep_get(), isolated_state(), _reset_doubles(), _BadBody, clean_faults(), TestResetViaCepGet

### Community 88 - "test_sheet_mapper.py"
Cohesion: 0.10
Nodes (3): TestSheetCols, TestSheetConstants, TestSlotColumns

### Community 90 - "FakeSheet"
Cohesion: 0.14
Nodes (5): FakeSheet, FakeTab, TestDifferences, TestFill, fill()

### Community 96 - "validate"
Cohesion: 0.06
Nodes (16): ConversionError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate(), normalize_decimal() (+8 more)

### Community 98 - "grid"
Cohesion: 0.22
Nodes (5): rows(), column(), TestOrders, grid(), table()

### Community 100 - "test_access.py"
Cohesion: 0.23
Nodes (4): empty_keychain(), encoded(), TestConnect, TestCredentials

### Community 101 - "frozen_datetime"
Cohesion: 0.18
Nodes (3): frozen_datetime(), _load_at(), test_seven_days_old_order_is_still_valid_after_midnight()

### Community 102 - "main"
Cohesion: 0.16
Nodes (6): sheets(), TestCertificate, TestFillAndCheck, TestTable, sheet_ids(), main()

### Community 103 - "BackendServer"
Cohesion: 0.09
Nodes (11): HTTPMethod, HTTPRequest, HTTPResponse, Observer, BackendServer, list_orders(), disconnect(), delete_meta() (+3 more)

### Community 137 - "_run"
Cohesion: 0.33
Nodes (3): connect(), open_sheet(), _run()

### Community 144 - "MetaRepository"
Cohesion: 0.11
Nodes (8): MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, MetaRepository, _post(), TestMetaRepositoryCredentials, TestMetaRepositoryTestMode

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau-backend`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1032 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **50 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ViaCepGetSpy` connect `ViaCepGetSpy` to `.test_environment_reaches_the_repositories`, `test_server.py`, `get_address`, `ViaCepRepository`, `ViaCepResponse`, `conftest.py`, `address/test_repository.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `ViaCepGetSpy` (e.g. with `viacep()` and `TestViaCepRepositoryCall`) actually correct?**
  _`ViaCepGetSpy` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau-backend` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MetaCredentials` be split into smaller, more focused modules?**
  _Cohesion score 0.059562841530054644 - nodes in this community are weakly interconnected._
- **Why does `MockDataSource` connect `MockDataSource` to `orders/test_service.py`, `DeliveriesRepository`, `DeliveriesSummary`, `_service`, `payments/test_service.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SheetBuilder` (e.g. with `TestFetch` and `TestFetch`) actually correct?**
  _`SheetBuilder` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `orders/service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1032258064516129 - nodes in this community are weakly interconnected._