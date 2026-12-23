# Graph Report - MC-Backend  (2026-12-23)

## Corpus Check
- 222 files · ~64,203 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 4, .toml 1, .typed 1)

## Summary
- 3195 nodes · 6781 edges · 191 communities (110 shown, 81 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 741 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `584e3329`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _handler.py
- MetaCredentials
- json
- OrdersRepository
- PaymentCols
- publish
- maria_cacau_backend/utils/__init__.py
- _SheetsViewModel
- shared/models.py
- test_usage.py
- properties
- SheetNormalizer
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
- Planilha de teste
- rules
- customization
- item/schema.json
- deliveries/response/example.json
- list/example.json
- payments/response/example.json
- test_import.py
- meta
- maria-cacau-backend
- delete_sheet
- pytest
- MetaRepository
- SheetBuilder
- CallSpy
- ViaCepGetSpy
- .to_model
- ViaCepResponse
- errors/test_mapper.py
- new_order
- fake_viacep_get
- payload.py
- TestBuildUserData
- errors_of
- TestOrderMapperProductsNote
- TestOrderMapperProducts
- conftest.py
- request/example.json
- parametrize
- TestViaCepRepositoryTransport
- _frame
- _runtime.py
- orders/test_service.py
- test_openapi.py
- CountingWorksheet
- test_utils.py
- MockDataSource
- Reader
- maria_cacau_backend/testing/__init__.py
- ObserverSpy
- _sheets.py
- current_api_usage
- validator.py
- test_address.py
- data_source/errors/_errors.py
- test_http.py
- SheetSpy
- _utils.py
- conversion/service.py
- MonkeyPatch
- RecordingVM
- build_event
- test_sheet_failures.py
- post
- cadastro
- test_sheet_mapper.py
- _row
- FakeSheet
- datetime
- test_numbers.py
- TestNormalizePhone
- TestAuthRoute
- sheet_order
- DeliveriesRepository
- sheet/orders.py
- codeql-config.yml
- test_access.py
- frozen_datetime
- sheets
- BackendServer
- TestGuardStorageContexts
- TestConversionErrors
- view_model
- CreationService
- .test_authentication_failures
- validate
- test_pending.py
- to_datetime
- test_text.py
- SheetCols
- creation/errors.py
- test_sheets.py
- TestIsReady
- access.py
- _run
- maria_cacau_backend/data_source/__init__.py
- GoogleSheetsDataSource
- properties
- FakeClient
- _server.py
- creation/test_route.py
- properties
- _FakeWorksheet
- snapshot
- leave_pending
- PendingOrders
- properties
- TestPendingOrdersDisk
- properties
- _Runtime
- is_valid_cpf_cnpj
- order_body
- orders/service.py
- properties
- parametrize
- MockOrderSheet
- name
- _product
- test_handler.py
- PaymentsRepository
- creation/test_service.py
- _viewmodel.py
- pending.py
- properties
- PaymentsMapper
- parametrize
- type
- creation/response/schema.json
- sheet/route.py
- _service
- properties
- test_viewmodel.py
- flask
- MC-Backend
- raise_pending
- test_faults.py
- TestOrderMapperFinancial
- _FakeSpreadsheet
- FakeHttpClient
- TestMetaRouteDelete
- .test_sum_may_differ_from_total
- shared/events.py
- creation/response/example.json

## God Nodes (most connected - your core abstractions)
1. `view_model()` - 61 edges
2. `ViaCepGetSpy` - 60 edges
3. `new_order()` - 58 edges
4. `order_body()` - 58 edges
5. `SheetBuilder` - 55 edges
6. `GoogleSheetsDataSource` - 46 edges
7. `SheetSpy` - 44 edges
8. `ObserverSpy` - 44 edges
9. `_row()` - 41 edges
10. `MetaRepository` - 40 edges

## Surprising Connections (you probably didn't know these)
- `Uso rápido` --references--> `BackendServer`  [INFERRED]
  README.md → src/maria_cacau_backend/_server.py
- `list_orders()` --calls--> `HTTPRequest`  [INFERRED]
  tests/data_source/test_sheet_failures.py → src/maria_cacau_backend/_http.py
- `get_address()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/address/test_route.py → src/maria_cacau_backend/_http.py
- `post_auth()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/auth/test_route.py → src/maria_cacau_backend/_http.py
- `post()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/orders/subfeatures/creation/test_route.py → src/maria_cacau_backend/_http.py

## Import Cycles
- 2-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/__init__.py`
- 3-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/__init__.py`
- 4-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/_order_row.py -> src/maria_cacau_backend/data_source/__init__.py`

## Communities (191 total, 81 thin omitted)

### Community 0 - "_handler.py"
Cohesion: 0.17
Nodes (9): ApiQuotaExceededError, ApiUnexpectedResponseError, NetworkTimeoutError, NetworkUnavailableError, SheetAccessDeniedError, SheetNotFoundError, handle_api(), wrapper() (+1 more)

### Community 1 - "MetaCredentials"
Cohesion: 0.06
Nodes (10): connect_meta(), disconnect_meta(), _is_filled(), MetaService, MetaCredentials, MetaSession, TestMetaRoutePut, TestMetaServiceConnect (+2 more)

### Community 4 - "PaymentCols"
Cohesion: 0.20
Nodes (9): PaymentCols, _meta_order(), meta_rows(), _orders(), _paid(), _Item, _money(), _Order (+1 more)

### Community 5 - "publish"
Cohesion: 0.05
Nodes (44): needs, permissions, uses, with, release-type, jobs, api-docs, publish (+36 more)

### Community 6 - "maria_cacau_backend/utils/__init__.py"
Cohesion: 0.16
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 7 - "_SheetsViewModel"
Cohesion: 0.11
Nodes (3): SheetColumnNotFoundError, normalize_order_number(), _SheetsViewModel

### Community 8 - "shared/models.py"
Cohesion: 0.15
Nodes (15): OrderMapper, Address, Customer, Customization, Delivery, Event, Financial, Meta (+7 more)

### Community 9 - "test_usage.py"
Cohesion: 0.15
Nodes (5): ApiUsage, start_api_usage(), start_usage_tracking(), fresh_context(), TestApiUsageLifecycle

### Community 10 - "properties"
Cohesion: 0.06
Nodes (31): additionalProperties, type, type, type, description, type, type, properties (+23 more)

### Community 12 - "address/service.py"
Cohesion: 0.09
Nodes (12): AddressError, InvalidZipError, ZipLookupUnavailableError, ZipNotFoundError, ZipAddress, get_address(), AddressMapper, AddressService (+4 more)

### Community 13 - "DeliveriesSummary"
Cohesion: 0.12
Nodes (9): DeliveriesSummary, DeliveryTypeCount, get_deliveries(), DeliveriesMapper, DeliveriesService, _service(), TestDeliveriesMapper, TestDeliveriesService (+1 more)

### Community 14 - "DataSourceSpy"
Cohesion: 0.09
Nodes (7): connect(), disconnect(), AuthService, DataSourceSpy, source(), TestAuthServiceConnect, TestAuthServiceDisconnect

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

### Community 33 - "Planilha de teste"
Cohesion: 0.40
Nodes (4): Conta e chave, Criar outra planilha, Planilha de teste, Refazer a conta de teste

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

### Community 45 - "MetaRepository"
Cohesion: 0.05
Nodes (18): MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, MetaRepository, _post(), configure(), post() (+10 more)

### Community 46 - "SheetBuilder"
Cohesion: 0.08
Nodes (5): grid(), TestFetch, TestFetchByOrderNumber, StaleRowsSpreadsheet, SheetBuilder

### Community 47 - "CallSpy"
Cohesion: 0.09
Nodes (8): get(), ready_data_source(), Row, TestOrdersNotReady, TestOrdersRoute, TestOrdersSubfeatureRoutes, CallSpy, DataSourceStub

### Community 48 - "ViaCepGetSpy"
Cohesion: 0.08
Nodes (6): get_address(), TestAddressRouteErrors, TestAddressRouteState, TestAddressRouteSuccess, ViaCepGetSpy, TestBackendServerEnvironment

### Community 50 - "ViaCepResponse"
Cohesion: 0.11
Nodes (7): ViaCepRepository, city_body(), TestViaCepRepositoryCall, TestViaCepRepositoryResponse, TestViaCepRepositoryUnavailable, install_viacep_spy(), ViaCepResponse

### Community 51 - "errors/test_mapper.py"
Cohesion: 0.12
Nodes (3): TestBackendErrorBody, TestGenericMapper, TestTranslate

### Community 52 - "new_order"
Cohesion: 0.06
Nodes (10): NewOrder, TestOrderCreation, cells_by_title(), TestOrderCells, TestUpdateCell, values_by_title(), cadastro_header(), new_order() (+2 more)

### Community 53 - "fake_viacep_get"
Cohesion: 0.08
Nodes (9): fail_next_viacep_get(), fake_viacep_get(), _FakeResponse, reset_viacep_get(), viacep_response(), _BadBody, clean_faults(), TestFakeViaCepGet (+1 more)

### Community 54 - "payload.py"
Cohesion: 0.10
Nodes (4): event_id_from_order_number(), event_time_from_payment_date(), TestEventId, TestEventTime

### Community 55 - "TestBuildUserData"
Cohesion: 0.12
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 56 - "errors_of"
Cohesion: 0.05
Nodes (8): errors_of(), fields_of(), TestParseOrderAllErrors, TestParseOrderFormats, TestParseOrderNumbers, TestParseOrderRequired, TestParseOrderShippingTypes, TestParseOrderTotal

### Community 59 - "conftest.py"
Cohesion: 0.15
Nodes (7): isolated_state(), meta_events(), meta_fault(), no_network(), observer(), _reset_doubles(), viacep()

### Community 60 - "request/example.json"
Cohesion: 0.05
Nodes (42): city, complement, neighborhood, number, state, street, zip, customer (+34 more)

### Community 62 - "TestViaCepRepositoryTransport"
Cohesion: 0.16
Nodes (3): _AdapterSpy, real_response(), TestViaCepRepositoryTransport

### Community 64 - "_runtime.py"
Cohesion: 0.10
Nodes (8): _create_client(), track_api_usage(), _get(), AppEvent, Environment, _NoOpObserver, Observer, create_sheets_client()

### Community 65 - "orders/test_service.py"
Cohesion: 0.18
Nodes (5): _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 66 - "test_openapi.py"
Cohesion: 0.12
Nodes (8): all_subclasses(), error_classes(), flask_routes(), spec(), spec_error_examples(), spec_routes(), TestSpecErrors, TestSpecRoutes

### Community 68 - "test_utils.py"
Cohesion: 0.11
Nodes (4): TestDateRange, TestNormalizeDate, TestToDatetime, TestToRanges

### Community 69 - "MockDataSource"
Cohesion: 0.13
Nodes (4): TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use(), MockDataSource

### Community 71 - "maria_cacau_backend/testing/__init__.py"
Cohesion: 0.15
Nodes (6): fail_next_meta_post(), fake_meta_post(), _FakeResponse, meta_error_response(), received_meta_events(), reset_meta_post()

### Community 72 - "ObserverSpy"
Cohesion: 0.13
Nodes (4): ObserverSpy, TestRuntimeConfiguredByServer, TestBackendServerUsageLog, UsageService

### Community 73 - "_sheets.py"
Cohesion: 0.11
Nodes (6): fail_next_connect(), fail_next_read(), raise_pending_connect(), raise_pending_write(), reset_faults(), _api_error()

### Community 74 - "current_api_usage"
Cohesion: 0.18
Nodes (5): current_api_usage(), log_usage(), TestTrackApiUsage, run(), tracked()

### Community 75 - "validator.py"
Cohesion: 0.11
Nodes (12): _address(), _cents(), _customer(), _customization(), _delivery(), _Fields, _money(), parse_order() (+4 more)

### Community 76 - "test_address.py"
Cohesion: 0.13
Nodes (3): TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 77 - "data_source/errors/_errors.py"
Cohesion: 0.11
Nodes (18): CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, InvalidDateFormatError (+10 more)

### Community 79 - "SheetSpy"
Cohesion: 0.08
Nodes (10): ConversionService, configured(), logged(), order(), sheet(), shop_clock(), TestConversionServiceAlreadySent, TestConversionServiceMetaErrors (+2 more)

### Community 80 - "_utils.py"
Cohesion: 0.13
Nodes (8): _is_valid_date(), date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_dicts(), to_ranges()

### Community 81 - "conversion/service.py"
Cohesion: 0.10
Nodes (6): ConversionEvent, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 82 - "MonkeyPatch"
Cohesion: 0.15
Nodes (4): ClientFactorySpies, no_prewarm(), spies(), TestCreateClient

### Community 85 - "test_sheet_failures.py"
Cohesion: 0.16
Nodes (5): FakeReply, FakeSession, list_orders(), TestSheetOpeningFailures, use_sheet()

### Community 86 - "post"
Cohesion: 0.10
Nodes (6): fail_next_write(), outcome(), post(), read_order(), TestCreationRoute, TestCreationRouteNotReady

### Community 87 - "cadastro"
Cohesion: 0.10
Nodes (3): cadastro(), TestReserve, SpreadsheetSpy

### Community 88 - "test_sheet_mapper.py"
Cohesion: 0.10
Nodes (3): TestSheetCols, TestSheetConstants, TestSlotColumns

### Community 89 - "_row"
Cohesion: 0.17
Nodes (3): _products(), _row(), TestOrderMapperDelivery

### Community 90 - "FakeSheet"
Cohesion: 0.13
Nodes (6): FakeSheet, FakeTab, TestDifferences, TestFill, TestFillAndCheck, main()

### Community 96 - "sheet_order"
Cohesion: 0.07
Nodes (7): TestValidateContact, TestValidateIgnored, TestValidateShopTimezone, TestValidateTotal, TestValidateWindow, days_ago(), sheet_order()

### Community 98 - "sheet/orders.py"
Cohesion: 0.17
Nodes (6): rows(), column(), TestOrders, _extra(), grid(), table()

### Community 100 - "test_access.py"
Cohesion: 0.23
Nodes (4): empty_keychain(), encoded(), TestConnect, TestCredentials

### Community 101 - "frozen_datetime"
Cohesion: 0.15
Nodes (3): frozen_datetime(), _load_at(), test_seven_days_old_order_is_still_valid_after_midnight()

### Community 102 - "sheets"
Cohesion: 0.22
Nodes (3): sheets(), TestCertificate, TestTable

### Community 103 - "BackendServer"
Cohesion: 0.07
Nodes (14): HTTPMethod, HTTPRequest, HTTPResponse, BackendServer, connect(), disconnect(), send_conversion(), sheet() (+6 more)

### Community 107 - "CreationService"
Cohesion: 0.13
Nodes (6): CreationRepository, post_order(), post_replacement(), post_retry(), CreationService, TestCreationServiceWriteFailure

### Community 109 - "validate"
Cohesion: 0.18
Nodes (10): ConversionError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate(), normalize_decimal() (+2 more)

### Community 110 - "test_pending.py"
Cohesion: 0.15
Nodes (5): fail_replace(), refuse(), folder(), stored(), TestPendingOrdersDiskFailure

### Community 113 - "SheetCols"
Cohesion: 0.17
Nodes (12): TooManyPaymentsError, _buyer_values(), _Columns, _delivery_values(), _financial_values(), _flag(), _Formula, _formulas() (+4 more)

### Community 114 - "creation/errors.py"
Cohesion: 0.16
Nodes (6): CreationError, InvalidOrderError, PendingNotFoundError, PendingOrderError, FieldError, TestCreationErrors

### Community 135 - "test_sheets.py"
Cohesion: 0.20
Nodes (6): cell(), marker(), send(), TestWriting, unmark(), worksheet()

### Community 137 - "access.py"
Cohesion: 0.19
Nodes (5): connect(), credentials(), _from_keychain(), open_sheet(), SheetAccessError

### Community 138 - "_run"
Cohesion: 0.21
Nodes (4): differences(), fill(), _tab(), _run()

### Community 140 - "GoogleSheetsDataSource"
Cohesion: 0.20
Nodes (4): GoogleSheetsDataSource, numbers(), TestFetch, TestUpdateOrder

### Community 141 - "properties"
Cohesion: 0.11
Nodes (19): minimum, type, properties, type, description, type, discount, pay_on_pickup (+11 more)

### Community 142 - "FakeClient"
Cohesion: 0.33
Nodes (3): FakeClient, TestOpenSheet, sheet_ids()

### Community 143 - "_server.py"
Cohesion: 0.20
Nodes (7): BackendError, generic_mapper(), translate(), BackendEvent, handle_backend_error(), handle_data_source_error(), handle_unexpected_error()

### Community 144 - "creation/test_route.py"
Cohesion: 0.14
Nodes (5): sheet(), connected(), new_service(), TestCreationRouteStorage, connect_fake_sheet()

### Community 145 - "properties"
Cohesion: 0.11
Nodes (17): type, description, required, type, minItems, type, properties, customization (+9 more)

### Community 149 - "_FakeWorksheet"
Cohesion: 0.17
Nodes (5): _display(), _FakeWorksheet, walk(), _money(), _StaleHandle

### Community 153 - "properties"
Cohesion: 0.12
Nodes (16): description, type, properties, required, type, description, type, description (+8 more)

### Community 155 - "properties"
Cohesion: 0.13
Nodes (15): properties, type, type, type, type, city, complement, neighborhood (+7 more)

### Community 157 - "is_valid_cpf_cnpj"
Cohesion: 0.18
Nodes (3): _check_digit(), is_valid_cpf_cnpj(), TestIsValidCpfCnpj

### Community 159 - "orders/service.py"
Cohesion: 0.20
Nodes (4): check_connection(), get_order(), get_orders(), OrdersMapper

### Community 160 - "properties"
Cohesion: 0.16
Nodes (14): properties, required, type, items, description, minimum, type, items (+6 more)

### Community 163 - "name"
Cohesion: 0.15
Nodes (13): description, type, minLength, type, gender, name, receiver, recipient (+5 more)

### Community 165 - "test_handler.py"
Cohesion: 0.18
Nodes (3): api_error(), FakeResponse, read()

### Community 168 - "_viewmodel.py"
Cohesion: 0.33
Nodes (6): update_cell(), _delete_marker(), _marker_id(), _next_order_number(), _next_replacement_number(), _parse_number()

### Community 169 - "pending.py"
Cohesion: 0.27
Nodes (3): CreationEvent, _path(), _write()

### Community 170 - "properties"
Cohesion: 0.18
Nodes (11): description, type, properties, required, type, type, type, address (+3 more)

### Community 171 - "PaymentsMapper"
Cohesion: 0.24
Nodes (3): get_payments_pendent(), PaymentsMapper, TestPaymentsMapper

### Community 173 - "type"
Cohesion: 0.20
Nodes (10): format, type, properties, type, date, event, type, description (+2 more)

### Community 174 - "creation/response/schema.json"
Cohesion: 0.20
Nodes (9): description, description, type, properties, number, required, $schema, title (+1 more)

### Community 175 - "sheet/route.py"
Cohesion: 0.27
Nodes (3): remove_sheet(), select_sheet(), SheetService

### Community 177 - "properties"
Cohesion: 0.22
Nodes (9): type, type, properties, type, type, box_art, box_name, label_name (+1 more)

### Community 180 - "MC-Backend"
Cohesion: 0.25
Nodes (7): Autor, Documentação, Instalar, MC-Backend, Requisitos, Rodar o código, Uso rápido

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau-backend`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1383 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **81 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ViaCepGetSpy` connect `ViaCepGetSpy` to `_runtime.py`, `address/service.py`, `pytest`, `ViaCepResponse`, `conftest.py`, `TestViaCepRepositoryTransport`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `ViaCepGetSpy` (e.g. with `viacep()` and `TestViaCepRepositoryCall`) actually correct?**
  _`ViaCepGetSpy` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau-backend` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MetaCredentials` be split into smaller, more focused modules?**
  _Cohesion score 0.05608322026232474 - nodes in this community are weakly interconnected._
- **Why does `MockDataSource` connect `MockDataSource` to `DeliveriesRepository`, `orders/test_service.py`, `maria_cacau_backend/data_source/__init__.py`, `pytest`, `DeliveriesSummary`, `_service`, `_frame`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `new_order()` (e.g. with `Customer` and `Customization`) actually correct?**
  _`new_order()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `publish` be split into smaller, more focused modules?**
  _Cohesion score 0.048484848484848485 - nodes in this community are weakly interconnected._