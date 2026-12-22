# Graph Report - MC-Backend  (2026-12-22)

## Corpus Check
- 193 files · ~48,021 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .toml 1, .typed 1)

## Summary
- 2407 nodes · 4909 edges · 149 communities (84 shown, 65 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 525 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `abe027ed`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- delete_sheet
- MetaCredentials
- access.py
- OrdersRepository
- maria_cacau_backend/data_source/__init__.py
- publish
- maria_cacau_backend/utils/__init__.py
- _SheetsViewModel
- mapper.py
- test_connection_flow.py
- properties
- GoogleSheetsDataSource
- address/errors.py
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
- conversion/route.py
- meta/test_repository.py
- SheetBuilder
- CallSpy
- ViaCepGetSpy
- _row
- ViaCepRepository
- BackendError
- address/service.py
- fake_viacep_get
- payload.py
- TestBuildUserData
- ObserverSpy
- TestOrderMapperProductsNote
- shared/test_mapper.py
- conftest.py
- .to_model
- parametrize
- address/test_repository.py
- payments/service.py
- _runtime.py
- orders/test_service.py
- test_openapi.py
- _sheets.py
- test_utils.py
- MockDataSource
- Reader
- maria_cacau_backend/testing/__init__.py
- SheetNormalizer
- TestRuntimeConfiguredByServer
- current_api_usage
- orders/route.py
- test_address.py
- data_source/errors/_errors.py
- validate
- SheetSpy
- _utils.py
- ConversionRepository
- test_google_sheets.py
- RecordingVM
- build_event
- FakeReply
- sheet/route.py
- conversion/events.py
- test_sheet_mapper.py
- TestOrderMapperDelivery
- FakeSheet
- TestFetch
- TestNormalizePhone
- BackendServer
- PostSpy
- sheet_order
- _frame
- maria_cacau_backend/testing/data/__init__.py
- SheetCols
- _service
- frozen_datetime
- test_main.py
- pytest
- TestGuardStorageContexts
- TestConversionErrors
- shared/events.py
- to_datetime
- .test_authentication_failures
- MetaRepository
- TestSheetConstants
- normalize_decimal
- test_text.py
- test_dates.py
- test_handler.py
- _viewmodel.py
- conversion/test_service.py
- _run
- fill
- OrderNotFoundError
- TestMetaRepositoryCredentials
- TestUpdateOrder
- FakeClient
- TestMetaRouteDelete
- TestMetaRepositoryTestMode
- TestHTTPResponseJson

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
- `connect()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/meta/test_connection_flow.py → src/maria_cacau_backend/_http.py
- `send_conversion()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/meta/test_connection_flow.py → src/maria_cacau_backend/_http.py
- `get()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/orders/test_route.py → src/maria_cacau_backend/_http.py
- `delete_sheet()` --calls--> `HTTPRequest`  [INFERRED]
  tests/test_server.py → src/maria_cacau_backend/_http.py

## Import Cycles
- 2-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/__init__.py`
- 3-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/__init__.py`

## Communities (149 total, 65 thin omitted)

### Community 1 - "MetaCredentials"
Cohesion: 0.06
Nodes (10): connect_meta(), disconnect_meta(), _is_filled(), MetaService, MetaCredentials, MetaSession, TestMetaRoutePut, TestMetaServiceConnect (+2 more)

### Community 2 - "access.py"
Cohesion: 0.12
Nodes (9): empty_keychain(), encoded(), TestConnect, TestCredentials, connect(), credentials(), _from_keychain(), SheetAccessError (+1 more)

### Community 4 - "maria_cacau_backend/data_source/__init__.py"
Cohesion: 0.14
Nodes (3): PaymentCols, ProductCols, SheetTabs

### Community 5 - "publish"
Cohesion: 0.05
Nodes (44): needs, permissions, uses, with, release-type, jobs, api-docs, publish (+36 more)

### Community 6 - "maria_cacau_backend/utils/__init__.py"
Cohesion: 0.18
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 7 - "_SheetsViewModel"
Cohesion: 0.12
Nodes (4): SheetColumnNotFoundError, normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 8 - "mapper.py"
Cohesion: 0.30
Nodes (11): Address, Customer, Customization, Delivery, Event, Financial, Meta, Order (+3 more)

### Community 9 - "test_connection_flow.py"
Cohesion: 0.13
Nodes (6): connect(), send_conversion(), sheet(), shop_clock(), TestMetaConnectionFlowWithoutSession, TestMetaConnectionFlowWithSession

### Community 10 - "properties"
Cohesion: 0.06
Nodes (31): additionalProperties, type, type, type, description, type, type, properties (+23 more)

### Community 13 - "DeliveriesSummary"
Cohesion: 0.09
Nodes (10): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, TestDeliveriesRepository, _service() (+2 more)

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
Cohesion: 0.20
Nodes (8): CI, Como rodar, Estrutura, MC-Backend, Conta e chave, Criar outra planilha, Planilha de teste, Refazer a conta de teste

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

### Community 45 - "meta/test_repository.py"
Cohesion: 0.10
Nodes (5): post(), TestMetaRepositoryPostChoice, fake_post(), real_post(), GraphResponse

### Community 46 - "SheetBuilder"
Cohesion: 0.06
Nodes (6): grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model(), SheetBuilder

### Community 47 - "CallSpy"
Cohesion: 0.08
Nodes (9): get(), ready_data_source(), Row, TestOrdersNotReady, TestOrdersRoute, TestOrdersSubfeatureRoutes, CallSpy, DataSourceStub (+1 more)

### Community 48 - "ViaCepGetSpy"
Cohesion: 0.09
Nodes (7): get_address(), TestAddressRouteErrors, TestAddressRouteState, TestAddressRouteSuccess, install_viacep_spy(), ViaCepGetSpy, ViaCepResponse

### Community 49 - "_row"
Cohesion: 0.09
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 50 - "ViaCepRepository"
Cohesion: 0.12
Nodes (6): ZipLookupUnavailableError, ViaCepRepository, city_body(), TestViaCepRepositoryCall, TestViaCepRepositoryResponse, TestViaCepRepositoryUnavailable

### Community 51 - "BackendError"
Cohesion: 0.09
Nodes (9): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), TestBackendErrorBody, TestGenericMapper (+1 more)

### Community 52 - "address/service.py"
Cohesion: 0.10
Nodes (9): InvalidZipError, ZipAddress, get_address(), AddressMapper, AddressService, _text(), TestAddressMapper, TestAddressServiceAddress (+1 more)

### Community 53 - "fake_viacep_get"
Cohesion: 0.07
Nodes (10): _get(), fail_next_viacep_get(), fake_viacep_get(), _FakeResponse, reset_viacep_get(), viacep_response(), _BadBody, clean_faults() (+2 more)

### Community 54 - "payload.py"
Cohesion: 0.10
Nodes (4): event_id_from_order_number(), event_time_from_payment_date(), TestEventId, TestEventTime

### Community 55 - "TestBuildUserData"
Cohesion: 0.12
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 56 - "ObserverSpy"
Cohesion: 0.12
Nodes (3): ObserverSpy, TestBackendServerUsageLog, UsageService

### Community 58 - "shared/test_mapper.py"
Cohesion: 0.11
Nodes (4): _product(), _products(), TestOrderMapperFinancial, TestOrderMapperProducts

### Community 59 - "conftest.py"
Cohesion: 0.12
Nodes (6): isolated_state(), meta_events(), meta_fault(), no_network(), observer(), viacep()

### Community 62 - "address/test_repository.py"
Cohesion: 0.14
Nodes (3): _AdapterSpy, real_response(), TestViaCepRepositoryTransport

### Community 63 - "payments/service.py"
Cohesion: 0.12
Nodes (5): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService, TestPaymentsMapper

### Community 64 - "_runtime.py"
Cohesion: 0.13
Nodes (6): AppEvent, Environment, _NoOpObserver, Observer, _Runtime, TestRuntime

### Community 65 - "orders/test_service.py"
Cohesion: 0.18
Nodes (5): _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 66 - "test_openapi.py"
Cohesion: 0.12
Nodes (8): all_subclasses(), error_classes(), flask_routes(), spec(), spec_error_examples(), spec_routes(), TestSpecErrors, TestSpecRoutes

### Community 67 - "_sheets.py"
Cohesion: 0.08
Nodes (10): fail_next_connect(), fail_next_read(), raise_pending(), raise_pending_connect(), _FakeClient, _FakeSpreadsheet, _FakeWorksheet, _trim() (+2 more)

### Community 68 - "test_utils.py"
Cohesion: 0.11
Nodes (4): TestDateRange, TestNormalizeDate, TestToDatetime, TestToRanges

### Community 69 - "MockDataSource"
Cohesion: 0.14
Nodes (4): TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), MockDataSource

### Community 71 - "maria_cacau_backend/testing/__init__.py"
Cohesion: 0.13
Nodes (8): _post(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, received_meta_events(), reset_meta_post(), _reset_doubles()

### Community 74 - "current_api_usage"
Cohesion: 0.08
Nodes (12): ApiUsage, current_api_usage(), start_api_usage(), track_api_usage(), log_usage(), start_usage_tracking(), FakeHttpClient, fresh_context() (+4 more)

### Community 75 - "orders/route.py"
Cohesion: 0.23
Nodes (4): check_connection(), get_order(), get_orders(), OrdersMapper

### Community 76 - "test_address.py"
Cohesion: 0.13
Nodes (3): TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 77 - "data_source/errors/_errors.py"
Cohesion: 0.11
Nodes (22): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+14 more)

### Community 78 - "validate"
Cohesion: 0.14
Nodes (11): ConversionError, MetaNotConfiguredError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, SheetStatus (+3 more)

### Community 79 - "SheetSpy"
Cohesion: 0.10
Nodes (6): ConversionService, meta_error_response(), sheet(), TestConversionServiceMetaErrors, TestConversionServiceSend, SheetSpy

### Community 80 - "_utils.py"
Cohesion: 0.14
Nodes (7): _is_valid_date(), date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_ranges()

### Community 82 - "test_google_sheets.py"
Cohesion: 0.17
Nodes (5): ClientFactorySpies, no_prewarm(), source(), spies(), TestCreateClient

### Community 85 - "FakeReply"
Cohesion: 0.17
Nodes (4): FakeReply, FakeSession, TestSheetOpeningFailures, use_sheet()

### Community 86 - "sheet/route.py"
Cohesion: 0.27
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 90 - "FakeSheet"
Cohesion: 0.13
Nodes (5): FakeSheet, FakeTab, TestDifferences, TestFill, TestFillAndCheck

### Community 94 - "BackendServer"
Cohesion: 0.09
Nodes (10): HTTPRequest, HTTPResponse, BackendServer, list_orders(), post_auth(), TestAuthRoute, disconnect(), delete_meta() (+2 more)

### Community 95 - "PostSpy"
Cohesion: 0.16
Nodes (3): configure(), TestMetaRepositorySendEvent, PostSpy

### Community 96 - "sheet_order"
Cohesion: 0.07
Nodes (7): TestValidateContact, TestValidateIgnored, TestValidateShopTimezone, TestValidateTotal, TestValidateWindow, days_ago(), sheet_order()

### Community 98 - "maria_cacau_backend/testing/data/__init__.py"
Cohesion: 0.19
Nodes (4): rows(), meta_rows(), column(), TestOrders

### Community 99 - "SheetCols"
Cohesion: 0.26
Nodes (9): SheetCols, _meta_order(), _orders(), _paid(), _Item, _money(), _Order, _row() (+1 more)

### Community 101 - "frozen_datetime"
Cohesion: 0.15
Nodes (3): frozen_datetime(), _load_at(), test_seven_days_old_order_is_still_valid_after_midnight()

### Community 102 - "test_main.py"
Cohesion: 0.15
Nodes (4): sheets(), TestCertificate, TestTable, main()

### Community 103 - "pytest"
Cohesion: 0.12
Nodes (3): HTTPMethod, BackendEvent, TestHTTPResponseIsSuccess

### Community 109 - "MetaRepository"
Cohesion: 0.18
Nodes (6): MetaAuthError, MetaRejectedError, MetaUnavailableError, MetaRepository, TestMetaRepositoryErrors, graph_error()

### Community 114 - "test_handler.py"
Cohesion: 0.18
Nodes (3): api_error(), FakeResponse, read()

### Community 135 - "_viewmodel.py"
Cohesion: 0.18
Nodes (4): SheetWriteError, UnexpectedSheetStructureError, _create_client(), create_sheets_client()

### Community 136 - "conversion/test_service.py"
Cohesion: 0.17
Nodes (6): configured(), logged(), order(), sheet(), shop_clock(), TestConversionServiceAlreadySent

### Community 137 - "_run"
Cohesion: 0.23
Nodes (5): open_sheet(), sheet_ids(), _run(), grid(), table()

### Community 138 - "fill"
Cohesion: 0.25
Nodes (3): differences(), fill(), _tab()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau-backend`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1028 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **65 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GoogleSheetsDataSource` connect `GoogleSheetsDataSource` to `_viewmodel.py`, `SheetNormalizer`, `TestUpdateOrder`, `test_google_sheets.py`, `RecordingVM`, `FakeReply`, `TestFetch`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `ViaCepGetSpy` (e.g. with `viacep()` and `TestViaCepRepositoryCall`) actually correct?**
  _`ViaCepGetSpy` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau-backend` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MetaCredentials` be split into smaller, more focused modules?**
  _Cohesion score 0.05576923076923077 - nodes in this community are weakly interconnected._
- **Why does `SheetCols` connect `SheetCols` to `maria_cacau_backend/testing/data/__init__.py`, `maria_cacau_backend/data_source/__init__.py`, `maria_cacau_backend/utils/__init__.py`, `_SheetsViewModel`, `mapper.py`, `_viewmodel.py`, `_run`, `OrderNotFoundError`, `DeliveriesSummary`, `validate`, `payload.py`, `TestBuildUserData`, `test_sheet_mapper.py`, `payments/service.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SheetBuilder` (e.g. with `TestFetch` and `TestFetch`) actually correct?**
  _`SheetBuilder` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `access.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1168091168091168 - nodes in this community are weakly interconnected._