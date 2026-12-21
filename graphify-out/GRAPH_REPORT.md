# Graph Report - MC-Backend  (2026-12-21)

## Corpus Check
- 177 files · ~41,017 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .toml 1, .typed 1)

## Summary
- 2261 nodes · 4606 edges · 135 communities (78 shown, 57 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 505 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `31043b0f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- data_source/errors/_errors.py
- MetaCredentials
- _sheets.py
- orders/service.py
- SheetCols
- publish
- maria_cacau_backend/utils/__init__.py
- _SheetsViewModel
- mapper.py
- _server.py
- properties
- GoogleSheetsDataSource
- address/test_repository.py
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
- payments/test_service.py
- MetaRepository
- SheetBuilder
- CallSpy
- ViaCepGetSpy
- _row
- ViaCepResponse
- BackendError
- AddressService
- fake_viacep_get
- payload.py
- TestBuildUserData
- delete_sheet
- ObserverSpy
- _product
- conftest.py
- .to_model
- parametrize
- TestViaCepRepositoryTransport
- payments/service.py
- _Runtime
- orders/test_service.py
- maria_cacau_backend/data_source/__init__.py
- _FakeWorksheet
- test_utils.py
- _use
- Reader
- maria_cacau_backend/testing/__init__.py
- SheetNormalizer
- ConversionService
- tracked
- send_conversion
- test_address.py
- _SheetsGuard
- validate
- conversion/test_service.py
- _utils.py
- ConversionRepository
- test_google_sheets.py
- _handler.py
- build_event
- FakeReply
- SheetSpy
- conversion/service.py
- test_sheet_mapper.py
- sheet_order
- TestValidateWindow
- TestFetch
- MockDataSource
- TestNormalizePhone
- TestAuthRoute
- test_validation.py
- parametrize
- _frame
- datetime
- _meta_orders.py
- _service
- test_meta_orders.py
- test_viacep.py
- test_http.py
- TestGuardStorageContexts
- TestConversionErrors
- TestUpdateOrder
- to_datetime
- .test_authentication_failures
- RecordingVM
- TestSheetConstants
- test_numbers.py
- test_text.py
- TestMetaRouteDelete
- FakeResponse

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

## Communities (135 total, 57 thin omitted)

### Community 0 - "data_source/errors/_errors.py"
Cohesion: 0.11
Nodes (19): ApiQuotaExceededError, ApiUnexpectedResponseError, DataSourceError, DataSourceNotReadyError, InvalidCredentialsError, InvalidDateFormatError, InvalidDateRangeError, NetworkTimeoutError (+11 more)

### Community 1 - "MetaCredentials"
Cohesion: 0.06
Nodes (10): connect_meta(), disconnect_meta(), _is_filled(), MetaService, MetaCredentials, MetaSession, TestMetaRoutePut, TestMetaServiceConnect (+2 more)

### Community 2 - "_sheets.py"
Cohesion: 0.12
Nodes (8): rows(), fail_next_connect(), fail_next_read(), raise_pending(), raise_pending_connect(), create_sheets_client(), _FakeClient, _FakeSpreadsheet

### Community 3 - "orders/service.py"
Cohesion: 0.11
Nodes (6): OrdersRepository, check_connection(), get_order(), get_orders(), OrdersMapper, OrdersService

### Community 4 - "SheetCols"
Cohesion: 0.16
Nodes (4): PaymentCols, ProductCols, SheetCols, SheetTabs

### Community 5 - "publish"
Cohesion: 0.05
Nodes (44): needs, permissions, uses, with, release-type, jobs, api-docs, publish (+36 more)

### Community 6 - "maria_cacau_backend/utils/__init__.py"
Cohesion: 0.16
Nodes (7): build_user_data(), _hash(), normalize_zip(), split_city_state(), state_from_zip(), normalize_phone(), strip_accents()

### Community 7 - "_SheetsViewModel"
Cohesion: 0.12
Nodes (4): SheetColumnNotFoundError, normalize_order_number(), to_dicts(), _SheetsViewModel

### Community 8 - "mapper.py"
Cohesion: 0.30
Nodes (11): Address, Customer, Customization, Delivery, Event, Financial, Meta, Order (+3 more)

### Community 9 - "_server.py"
Cohesion: 0.09
Nodes (12): HTTPMethod, HTTPRequest, HTTPResponse, Environment, Observer, BackendEvent, BackendServer, list_orders() (+4 more)

### Community 10 - "properties"
Cohesion: 0.06
Nodes (31): additionalProperties, type, type, type, description, type, type, properties (+23 more)

### Community 12 - "address/test_repository.py"
Cohesion: 0.14
Nodes (6): AddressError, InvalidZipError, ZipLookupUnavailableError, ZipNotFoundError, _get(), _text()

### Community 13 - "DeliveriesSummary"
Cohesion: 0.07
Nodes (13): put_conversion(), DeliveriesSummary, DeliveryTypeCount, DeliveriesRepository, get_deliveries(), DeliveriesMapper, DeliveriesService, remove_sheet() (+5 more)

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

### Community 45 - "MetaRepository"
Cohesion: 0.05
Nodes (18): MetaAuthError, MetaNotConfiguredError, MetaRejectedError, MetaUnavailableError, MetaRepository, _post(), configure(), post() (+10 more)

### Community 46 - "SheetBuilder"
Cohesion: 0.06
Nodes (6): grid(), TestFetch, TestFetchByOrderNumber, TestUpdateOrder, view_model(), SheetBuilder

### Community 47 - "CallSpy"
Cohesion: 0.08
Nodes (9): get(), ready_data_source(), Row, TestOrdersNotReady, TestOrdersRoute, TestOrdersSubfeatureRoutes, CallSpy, DataSourceStub (+1 more)

### Community 48 - "ViaCepGetSpy"
Cohesion: 0.10
Nodes (5): get_address(), TestAddressRouteErrors, TestAddressRouteState, TestAddressRouteSuccess, ViaCepGetSpy

### Community 49 - "_row"
Cohesion: 0.08
Nodes (3): _row(), TestOrderMapperOptionalFields, TestOrderMapperPayments

### Community 50 - "ViaCepResponse"
Cohesion: 0.13
Nodes (6): ViaCepRepository, city_body(), TestViaCepRepositoryCall, TestViaCepRepositoryResponse, TestViaCepRepositoryUnavailable, ViaCepResponse

### Community 51 - "BackendError"
Cohesion: 0.09
Nodes (9): BackendError, generic_mapper(), translate(), handle_backend_error(), handle_data_source_error(), handle_unexpected_error(), TestBackendErrorBody, TestGenericMapper (+1 more)

### Community 52 - "AddressService"
Cohesion: 0.12
Nodes (7): ZipAddress, get_address(), AddressMapper, AddressService, TestAddressMapper, TestAddressServiceAddress, TestAddressServiceZip

### Community 53 - "fake_viacep_get"
Cohesion: 0.11
Nodes (5): fail_next_viacep_get(), fake_viacep_get(), _FakeResponse, viacep_response(), TestFakeViaCepGet

### Community 54 - "payload.py"
Cohesion: 0.09
Nodes (4): event_id_from_order_number(), event_time_from_payment_date(), TestEventId, TestEventTime

### Community 55 - "TestBuildUserData"
Cohesion: 0.12
Nodes (3): sha(), TestBuildUserData, user_order()

### Community 56 - "delete_sheet"
Cohesion: 0.09
Nodes (5): delete_sheet(), server(), TestBackendServerEnvironment, TestBackendServerUsageLog, UsageService

### Community 57 - "ObserverSpy"
Cohesion: 0.10
Nodes (4): MapperEvent, _products(), TestOrderMapperProductsNote, ObserverSpy

### Community 58 - "_product"
Cohesion: 0.09
Nodes (3): _product(), TestOrderMapperFinancial, TestOrderMapperProducts

### Community 59 - "conftest.py"
Cohesion: 0.11
Nodes (7): isolated_state(), meta_events(), meta_fault(), no_network(), observer(), viacep(), install_viacep_spy()

### Community 62 - "TestViaCepRepositoryTransport"
Cohesion: 0.16
Nodes (3): _AdapterSpy, real_response(), TestViaCepRepositoryTransport

### Community 63 - "payments/service.py"
Cohesion: 0.14
Nodes (4): PaymentsRepository, get_payments_pendent(), PaymentsMapper, PaymentsService

### Community 64 - "_Runtime"
Cohesion: 0.11
Nodes (5): AppEvent, _NoOpObserver, _Runtime, TestRuntime, TestRuntimeConfiguredByServer

### Community 65 - "orders/test_service.py"
Cohesion: 0.16
Nodes (5): _row(), _service(), TestOrdersMapper, TestOrdersServiceByNumber, TestOrdersServiceByPeriod

### Community 66 - "maria_cacau_backend/data_source/__init__.py"
Cohesion: 0.15
Nodes (7): ApiUsage, current_api_usage(), start_api_usage(), log_usage(), start_usage_tracking(), fresh_context(), TestApiUsageLifecycle

### Community 67 - "_FakeWorksheet"
Cohesion: 0.15
Nodes (4): _FakeWorksheet, _trim(), CountingWorksheet, FailingWriteWorksheet

### Community 68 - "test_utils.py"
Cohesion: 0.11
Nodes (4): TestDateRange, TestNormalizeDate, TestToDatetime, TestToRanges

### Community 69 - "_use"
Cohesion: 0.16
Nodes (3): TestOrdersRepositoryNumber, TestOrdersRepositoryPeriod, _use()

### Community 70 - "Reader"
Cohesion: 0.15
Nodes (4): api_error(), Reader, TestHandleApi, read()

### Community 71 - "maria_cacau_backend/testing/__init__.py"
Cohesion: 0.16
Nodes (7): reset_faults(), fail_next_meta_post(), fake_meta_post(), _FakeResponse, received_meta_events(), reset_meta_post(), _reset_doubles()

### Community 73 - "ConversionService"
Cohesion: 0.16
Nodes (3): ConversionService, TestConversionServicePreconditions, TestConversionServiceSend

### Community 74 - "tracked"
Cohesion: 0.14
Nodes (4): FakeHttpClient, TestTrackApiUsage, run(), tracked()

### Community 75 - "send_conversion"
Cohesion: 0.15
Nodes (6): connect(), send_conversion(), sheet(), shop_clock(), TestMetaConnectionFlowWithoutSession, TestMetaConnectionFlowWithSession

### Community 76 - "test_address.py"
Cohesion: 0.13
Nodes (3): TestNormalizeZip, TestSplitCityState, TestStateFromZip

### Community 77 - "_SheetsGuard"
Cohesion: 0.15
Nodes (7): CredentialsFileCorruptedError, CredentialsFileNotFoundError, CredentialsFormatError, CredentialsSaveError, SheetFieldNotWritableError, SheetIdInvalidError, _SheetsGuard

### Community 78 - "validate"
Cohesion: 0.23
Nodes (9): ConversionError, NoContactError, NoPaymentDateError, OrderIgnoredError, OutsideWindowError, ZeroTotalError, validate(), normalize_decimal() (+1 more)

### Community 79 - "conversion/test_service.py"
Cohesion: 0.18
Nodes (6): configured(), logged(), order(), sheet(), shop_clock(), TestConversionServiceAlreadySent

### Community 80 - "_utils.py"
Cohesion: 0.14
Nodes (7): _is_valid_date(), date_range(), DateFormat, normalize_date(), normalize_header(), to_datetime(), to_ranges()

### Community 81 - "ConversionRepository"
Cohesion: 0.17
Nodes (4): SheetStatus, ConversionRepository, TestConversionRepositoryGetByNumber, TestConversionRepositoryMark

### Community 82 - "test_google_sheets.py"
Cohesion: 0.17
Nodes (5): ClientFactorySpies, no_prewarm(), source(), spies(), TestCreateClient

### Community 85 - "FakeReply"
Cohesion: 0.17
Nodes (4): FakeReply, FakeSession, TestSheetOpeningFailures, use_sheet()

### Community 86 - "SheetSpy"
Cohesion: 0.17
Nodes (3): meta_error_response(), TestConversionServiceMetaErrors, SheetSpy

### Community 99 - "_meta_orders.py"
Cohesion: 0.32
Nodes (8): _meta_order(), meta_rows(), _orders(), _paid(), _Item, _money(), _Order, _row()

### Community 102 - "test_viacep.py"
Cohesion: 0.20
Nodes (4): reset_viacep_get(), _BadBody, clean_faults(), TestResetViaCepGet

## Knowledge Gaps
- **1 isolated node(s):** `maria-cacau-backend`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 978 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **57 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ViaCepGetSpy` connect `ViaCepGetSpy` to `pytest`, `address/test_repository.py`, `ViaCepResponse`, `AddressService`, `delete_sheet`, `conftest.py`, `TestViaCepRepositoryTransport`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `ViaCepGetSpy` (e.g. with `viacep()` and `TestViaCepRepositoryCall`) actually correct?**
  _`ViaCepGetSpy` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `maria-cacau-backend` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `data_source/errors/_errors.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10975609756097561 - nodes in this community are weakly interconnected._
- **Why does `MetaCredentials` connect `MetaCredentials` to `ConversionService`, `MetaRepository`, `conversion/test_service.py`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `SheetBuilder` (e.g. with `TestFetch` and `TestFetch`) actually correct?**
  _`SheetBuilder` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `MetaCredentials` be split into smaller, more focused modules?**
  _Cohesion score 0.05563093622795115 - nodes in this community are weakly interconnected._