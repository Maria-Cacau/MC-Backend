# Graph Report - MC-Backend  (2026-12-29)

## Corpus Check
- 222 files · ~64,503 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 4, .toml 1, .typed 1)

## Summary
- 3202 nodes · 6793 edges · 188 communities (112 shown, 76 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 741 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `cb5c7e25`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MetaCredentials
- MetaService
- google_sheet.py
- OrdersRepository
- _meta_orders.py
- publish
- maria_cacau_backend/utils/__init__.py
- _SheetsViewModel
- validator.py
- parse_order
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
- requests
- CallSpy
- MetaRepository
- view_model
- orders/test_route.py
- ViaCepGetSpy
- _row
- ViaCepRepository
- BackendError
- TestOrderCells
- fail_next_viacep_get
- payload.py
- TestBuildUserData
- order_body
- TestOrderMapperProductsNote
- TestOrderMapperProducts
- conftest.py
- request/example.json
- parametrize
- TestViaCepRepositoryTransport
- payments/test_service.py
- _google_sheets.py
- _service
- test_openapi.py
- CountingWorksheet
- test_utils.py
- _use
- Reader
- maria_cacau_backend/testing/__init__.py
- ObserverSpy
- _sheets.py
- maria_cacau_backend/data_source/__init__.py
- _Fields
- test_address.py
- data_source/errors/_errors.py
- test_http.py
- SheetSpy
- _utils.py
- conversion/service.py
- .to_model
- DataSourceStub
- build_event
- FakeReply
- post
- new_order
- test_sheet_mapper.py
- TestOrderMapperDelivery
- FakeSheet
- test_payload.py
- test_numbers.py
- TestNormalizePhone
- auth/test_route.py
- meta/repository.py
- validate
- MockDataSource
- _run
- codeql-config.yml
- credentials
- frozen_datetime
- main
- BackendServer
- TestGuardStorageContexts
- TestConversionErrors
- SheetBuilder
- CreationService
- .test_authentication_failures
- test_viacep.py
- test_pending.py
- to_datetime
- test_text.py
- NewOrder
- dataclasses
- test_sheets.py
- GoogleSheetsDataSource
- fill
- PaymentCols
- .test_environment_reaches_the_repositories
- properties
- FakeClient
- ViaCepResponse
- pytest
- properties
- _FakeWorksheet
- TestRuntimeConfiguredByServer
- leave_pending
- PendingOrders
- properties
- .test_unusable_folder_falls_back_to_memory
- properties
- _Runtime
- is_valid_cpf_cnpj
- TestCreationServiceCreate
- orders/service.py
- properties
- parametrize
- MockOrderSheet
- name
- _product
- test_handler.py
- creation/service.py
- .test_pending_is_saved_between_reservation_and_write
- _viewmodel.py
- pending.py
- properties
- .write_cells
- parametrize
- type
- creation/response/schema.json
- TestSheetConstants
- connect_fake_sheet
- properties
- test_viewmodel.py
- conversion/route.py
- MC-Backend
- creation/route.py
- test_faults.py
- TestOrderMapperFinancial
- sheet
- FakeHttpClient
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
- `get_address()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/address/test_route.py → src/maria_cacau_backend/_http.py
- `post_auth()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/auth/test_route.py → src/maria_cacau_backend/_http.py
- `post()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/orders/subfeatures/creation/test_route.py → src/maria_cacau_backend/_http.py
- `read_order()` --calls--> `HTTPRequest`  [INFERRED]
  tests/features/orders/subfeatures/creation/test_route.py → src/maria_cacau_backend/_http.py

## Import Cycles
- 2-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/__init__.py`
- 3-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/__init__.py`
- 4-file cycle: `src/maria_cacau_backend/data_source/__init__.py -> src/maria_cacau_backend/data_source/_google_sheets.py -> src/maria_cacau_backend/data_source/_viewmodel.py -> src/maria_cacau_backend/data_source/_order_row.py -> src/maria_cacau_backend/data_source/__init__.py`

## Communities (188 total, 76 thin omitted)

### Community 0 - "MetaCredentials"
Cohesion: 0.12
Nodes (4): MetaCredentials, MetaSession, TestMetaRoutePut, TestMetaSession

### Community 1 - "MetaService"
Cohesion: 0.10
Nodes (6): connect_meta(), disconnect_meta(), _is_filled(), MetaService, TestMetaServiceConnect, TestMetaServiceDisconnect

### Community 4 - "_meta_orders.py"
Cohesion: 0.27
Nodes (9): _meta_order(), meta_rows(), _orders(), _paid(), _Item, _money(), _Order, _row() (+1 more)

### Community 5 - "publish"
Cohesion: 0.05
Nodes (44): needs, permissions, uses, with, release-type, jobs, api-docs, publish (+36 more)

### Community 6 - "maria_cacau_backend/utils/__init__.py"
Cohesion: 0.16
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 7 - "_SheetsViewModel"
Cohesion: 0.10
Nodes (5): OrderNotFoundError, SheetColumnNotFoundError, normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 8 - "validator.py"
Cohesion: 0.16
Nodes (19): _address(), _customization(), _products(), _receiver(), Address, Customer, Customization, Delivery (+11 more)

### Community 9 - "parse_order"
Cohesion: 0.12
Nodes (8): _cents(), _customer(), _delivery(), _money(), parse_order(), _payments(), _ships(), TestParseOrderShippingTypes

### Community 10 - "properties"
Cohesion: 0.06
Nodes (31): additionalProperties, type, type, type, description, type, type, properties (+23 more)

### Community 12 - "address/service.py"
Cohesion: 0.10
Nodes (9): InvalidZipError, ZipAddress, get_address(), AddressMapper, AddressService, _text(), TestAddressMapper, TestAddressServiceAddress (+1 more)

### Community 13 - "DeliveriesSummary"
Cohesion: 0.11
Nodes (9): DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, _service(), TestDeliveriesMapper (+1 more)

### Community 14 - "DataSourceSpy"
Cohesion: 0.06
Nodes (10): connect(), disconnect(), AuthService, remove_sheet(), select_sheet(), SheetService, DataSourceSpy, source() (+2 more)

### Community 15 - "deliveries/response/schema.json"
Cohesion: 0.08
Nodes (23): minimum, type, items, type, properties, required, type, properties (+15 more)

### Community 16 - "pipeline"
Cohesion: 0.07
Nodes (29): if, permissions, uses, concurrency, cancel-in-progress, group, jobs, actions-flow-diff (+21 more)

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

### Community 43 - "requests"
Cohesion: 0.19
Nodes (5): AddressError, ZipLookupUnavailableError, ZipNotFoundError, _get(), fake_viacep_get()

### Community 44 - "CallSpy"
Cohesion: 0.09
Nodes (5): TestSheetRoute, CallSpy, delete_sheet(), TestBackendServerBridge, TestBackendServerErrors

### Community 45 - "MetaRepository"
Cohesion: 0.06
Nodes (14): MetaNotConfiguredError, MetaRepository, configure(), post(), TestMetaRepositoryCredentials, TestMetaRepositoryErrors, TestMetaRepositoryPostChoice, fake_post() (+6 more)

### Community 46 - "view_model"
Cohesion: 0.09
Nodes (4): grid(), TestFetch, TestFetchByOrderNumber, view_model()

### Community 47 - "orders/test_route.py"
Cohesion: 0.11
Nodes (6): HTTPMethod, get(), Row, TestOrdersNotReady, TestOrdersRoute, TestOrdersSubfeatureRoutes

### Community 48 - "ViaCepGetSpy"
Cohesion: 0.11
Nodes (5): get_address(), TestAddressRouteErrors, TestAddressRouteState, TestAddressRouteSuccess, ViaCepGetSpy

### Community 49 - "_row"
Cohesion: 0.13
Nodes (3): _products(), _row(), TestOrderMapperOptionalFields

### Community 50 - "ViaCepRepository"
Cohesion: 0.12
Nodes (5): ViaCepRepository, city_body(), TestViaCepRepositoryCall, TestViaCepRepositoryResponse, TestViaCepRepositoryUnavailable

### Community 51 - "BackendError"
Cohesion: 0.09
Nodes (9): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), TestBackendErrorBody, TestGenericMapper (+1 more)

### Community 52 - "TestOrderCells"
Cohesion: 0.06
Nodes (7): cells_by_title(), TestOrderCells, TestUpdateCell, values_by_title(), cadastro_header(), payments(), products()

### Community 53 - "fail_next_viacep_get"
Cohesion: 0.10
Nodes (4): fail_next_viacep_get(), _FakeResponse, viacep_response(), TestFakeViaCepGet

### Community 54 - "payload.py"
Cohesion: 0.10
Nodes (4): event_id_from_order_number(), event_time_from_payment_date(), TestEventId, TestEventTime

### Community 55 - "TestBuildUserData"
Cohesion: 0.13
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 56 - "order_body"
Cohesion: 0.06
Nodes (9): errors_of(), fields_of(), TestParseOrderAllErrors, TestParseOrderFormats, TestParseOrderNumbers, TestParseOrderPayments, TestParseOrderRequired, TestParseOrderTotal (+1 more)

### Community 59 - "conftest.py"
Cohesion: 0.15
Nodes (5): meta_events(), meta_fault(), no_network(), observer(), viacep()

### Community 60 - "request/example.json"
Cohesion: 0.05
Nodes (42): city, complement, neighborhood, number, state, street, zip, customer (+34 more)

### Community 62 - "TestViaCepRepositoryTransport"
Cohesion: 0.16
Nodes (3): _AdapterSpy, real_response(), TestViaCepRepositoryTransport

### Community 63 - "payments/test_service.py"
Cohesion: 0.06
Nodes (9): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService, _frame(), TestPaymentsRepository, _service(), TestPaymentsMapper (+1 more)

### Community 64 - "_google_sheets.py"
Cohesion: 0.21
Nodes (4): _create_client(), track_api_usage(), Environment, create_sheets_client()

### Community 65 - "_service"
Cohesion: 0.19
Nodes (5): _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 66 - "test_openapi.py"
Cohesion: 0.12
Nodes (8): all_subclasses(), error_classes(), flask_routes(), spec(), spec_error_examples(), spec_routes(), TestSpecErrors, TestSpecRoutes

### Community 68 - "test_utils.py"
Cohesion: 0.11
Nodes (4): TestDateRange, TestNormalizeDate, TestToDatetime, TestToRanges

### Community 69 - "_use"
Cohesion: 0.18
Nodes (3): TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use()

### Community 71 - "maria_cacau_backend/testing/__init__.py"
Cohesion: 0.12
Nodes (10): fail_next_connect(), fail_next_read(), reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, received_meta_events(), reset_meta_post() (+2 more)

### Community 72 - "ObserverSpy"
Cohesion: 0.15
Nodes (3): ObserverSpy, TestBackendServerUsageLog, UsageService

### Community 73 - "_sheets.py"
Cohesion: 0.12
Nodes (5): raise_pending_connect(), raise_pending_write(), _api_error(), _FakeClient, _FakeSpreadsheet

### Community 74 - "maria_cacau_backend/data_source/__init__.py"
Cohesion: 0.10
Nodes (10): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking(), fresh_context(), TestApiUsageLifecycle, TestTrackApiUsage (+2 more)

### Community 76 - "test_address.py"
Cohesion: 0.13
Nodes (3): TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 77 - "data_source/errors/_errors.py"
Cohesion: 0.08
Nodes (27): ApiQuotaExceededError, ApiUnexpectedResponseError, CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, DataSourceError, DataSourceNotReadyError (+19 more)

### Community 79 - "SheetSpy"
Cohesion: 0.08
Nodes (13): ConversionService, meta_error_response(), TestMetaConnectionFlowWithoutSession, configured(), logged(), order(), sheet(), shop_clock() (+5 more)

### Community 80 - "_utils.py"
Cohesion: 0.21
Nodes (5): date_range(), DateFormat, normalize_header(), to_datetime(), to_ranges()

### Community 81 - "conversion/service.py"
Cohesion: 0.09
Nodes (6): ConversionEvent, SheetStatus, ConversionRepository, sheet(), TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 83 - "DataSourceStub"
Cohesion: 0.18
Nodes (4): sheet(), shop_clock(), ready_data_source(), DataSourceStub

### Community 85 - "FakeReply"
Cohesion: 0.17
Nodes (4): FakeReply, FakeSession, TestSheetOpeningFailures, use_sheet()

### Community 86 - "post"
Cohesion: 0.10
Nodes (6): fail_next_write(), outcome(), post(), read_order(), TestCreationRoute, TestCreationRouteNotReady

### Community 87 - "new_order"
Cohesion: 0.08
Nodes (5): cadastro(), snapshot(), TestReserve, TestWriteOrder, new_order()

### Community 90 - "FakeSheet"
Cohesion: 0.13
Nodes (5): FakeSheet, FakeTab, TestDifferences, TestFill, differences()

### Community 95 - "meta/repository.py"
Cohesion: 0.25
Nodes (4): MetaAuthError, MetaRejectedError, MetaUnavailableError, _post()

### Community 96 - "validate"
Cohesion: 0.06
Nodes (16): ConversionError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate(), normalize_decimal() (+8 more)

### Community 98 - "_run"
Cohesion: 0.19
Nodes (6): rows(), column(), TestOrders, _run(), grid(), table()

### Community 100 - "credentials"
Cohesion: 0.11
Nodes (8): empty_keychain(), encoded(), TestConnect, TestCredentials, connect(), credentials(), SheetAccessError, _write_certificate()

### Community 101 - "frozen_datetime"
Cohesion: 0.17
Nodes (3): frozen_datetime(), _load_at(), test_seven_days_old_order_is_still_valid_after_midnight()

### Community 102 - "main"
Cohesion: 0.19
Nodes (4): TestCertificate, TestFillAndCheck, TestTable, main()

### Community 103 - "BackendServer"
Cohesion: 0.07
Nodes (13): HTTPRequest, HTTPResponse, BackendServer, list_orders(), connect(), disconnect(), send_conversion(), TestMetaConnectionFlowWithSession (+5 more)

### Community 106 - "SheetBuilder"
Cohesion: 0.08
Nodes (4): TestUpdateOrder, SpreadsheetSpy, StaleRowsSpreadsheet, SheetBuilder

### Community 107 - "CreationService"
Cohesion: 0.20
Nodes (3): CreationRepository, CreationService, TestCreationServiceWriteFailure

### Community 109 - "test_viacep.py"
Cohesion: 0.20
Nodes (4): reset_viacep_get(), _BadBody, clean_faults(), TestResetViaCepGet

### Community 110 - "test_pending.py"
Cohesion: 0.14
Nodes (6): fail_replace(), refuse(), folder(), stored(), TestPendingOrdersDiskFailure, TestPendingOrdersTestEnvironment

### Community 113 - "NewOrder"
Cohesion: 0.17
Nodes (12): _buyer_values(), _Columns, _delivery_values(), _financial_values(), _flag(), _Formula, _formulas(), order_cells() (+4 more)

### Community 114 - "dataclasses"
Cohesion: 0.16
Nodes (6): CreationError, InvalidOrderError, PendingNotFoundError, PendingOrderError, FieldError, TestCreationErrors

### Community 135 - "test_sheets.py"
Cohesion: 0.20
Nodes (6): cell(), marker(), send(), TestWriting, unmark(), worksheet()

### Community 136 - "GoogleSheetsDataSource"
Cohesion: 0.06
Nodes (12): GoogleSheetsDataSource, ClientFactorySpies, no_prewarm(), numbers(), source(), spies(), TestCreateClient, TestFetch (+4 more)

### Community 138 - "fill"
Cohesion: 0.31
Nodes (3): _column_formats(), fill(), _tab()

### Community 139 - "PaymentCols"
Cohesion: 0.16
Nodes (3): PaymentCols, ProductCols, SheetTabs

### Community 141 - "properties"
Cohesion: 0.11
Nodes (19): minimum, type, properties, type, description, type, discount, pay_on_pickup (+11 more)

### Community 142 - "FakeClient"
Cohesion: 0.21
Nodes (5): FakeClient, TestOpenSheet, sheets(), open_sheet(), sheet_ids()

### Community 144 - "pytest"
Cohesion: 0.11
Nodes (3): _NoOpObserver, Observer, BackendEvent

### Community 145 - "properties"
Cohesion: 0.11
Nodes (17): type, description, required, type, minItems, type, properties, customization (+9 more)

### Community 149 - "_FakeWorksheet"
Cohesion: 0.16
Nodes (4): raise_pending(), _FakeWorksheet, _trim(), _StaleHandle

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
Cohesion: 0.24
Nodes (8): TooManyReplacementsError, update_cell(), _delete_marker(), _marker_id(), _next_order_number(), _next_replacement_number(), _parse_number(), AppEvent

### Community 170 - "properties"
Cohesion: 0.18
Nodes (11): description, type, properties, required, type, type, type, address (+3 more)

### Community 171 - ".write_cells"
Cohesion: 0.33
Nodes (3): _display(), walk(), _money()

### Community 173 - "type"
Cohesion: 0.20
Nodes (10): format, type, properties, type, date, event, type, description (+2 more)

### Community 174 - "creation/response/schema.json"
Cohesion: 0.20
Nodes (9): description, description, type, properties, number, required, $schema, title (+1 more)

### Community 176 - "connect_fake_sheet"
Cohesion: 0.33
Nodes (3): connected(), new_service(), connect_fake_sheet()

### Community 177 - "properties"
Cohesion: 0.22
Nodes (9): type, type, properties, type, type, box_art, box_name, label_name (+1 more)

### Community 180 - "MC-Backend"
Cohesion: 0.25
Nodes (7): Autor, Documentação, Instalar, MC-Backend, Requisitos, Rodar o código, Uso rápido

### Community 181 - "creation/route.py"
Cohesion: 0.47
Nodes (3): post_order(), post_replacement(), post_retry()

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau-backend`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1387 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **76 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SheetCols` connect `NewOrder` to `validate`, `_run`, `_meta_orders.py`, `maria_cacau_backend/utils/__init__.py`, `_SheetsViewModel`, `_viewmodel.py`, `validator.py`, `maria_cacau_backend/data_source/__init__.py`, `PaymentCols`, `DeliveriesSummary`, `conversion/service.py`, `payload.py`, `TestBuildUserData`, `test_sheet_mapper.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `ViaCepGetSpy` (e.g. with `viacep()` and `TestViaCepRepositoryCall`) actually correct?**
  _`ViaCepGetSpy` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau-backend` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `MetaCredentials` be split into smaller, more focused modules?**
  _Cohesion score 0.11827956989247312 - nodes in this community are weakly interconnected._
- **Why does `order_body()` connect `order_body` to `BackendServer`, `.test_pending_is_saved_between_reservation_and_write`, `parse_order`, `validator.py`, `CreationService`, `pytest`, `post`, `leave_pending`, `TestCreationServiceCreate`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `new_order()` (e.g. with `Customer` and `Customization`) actually correct?**
  _`new_order()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `MetaService` be split into smaller, more focused modules?**
  _Cohesion score 0.0962566844919786 - nodes in this community are weakly interconnected._