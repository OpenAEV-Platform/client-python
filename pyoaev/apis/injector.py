from pyoaev.base import RESTManager, RESTObject
from pyoaev.mixins import CreateMixin, GetMixin, ListMixin, UpdateMixin
from pyoaev.utils import RequiredOptional


class Injector(RESTObject):
    pass


class InjectorManager(GetMixin, ListMixin, CreateMixin, UpdateMixin, RESTManager):
    _path = "/injectors"
    _obj_cls = Injector
    _create_attrs = RequiredOptional(
        required=(
            "injector_id",
            "injector_name",
            "injector_type",
            "injector_contracts",
        ),
        optional=(
            "injector_custom_contracts",
            "injector_category",
            "injector_executor_commands",
            "injector_executor_clear_commands",
            # Publisher/author of the injector's contracts, declared in the
            # connector source code (not user config). The platform attributes
            # every contract of this injector to an organization of this name.
            "injector_author",
            # Start time of the injector process (ISO 8601). The platform
            # fails the injects a previous process received and lost when
            # this changes (the injector restarted).
            "injector_started_at",
            "injector_commit",
        ),
    )
