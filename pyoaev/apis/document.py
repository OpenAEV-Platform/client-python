import warnings
from typing import Any, Dict

from pyoaev import exceptions as exc
from pyoaev.base import RESTManager, RESTObject


class Document(RESTObject):
    _id_attr = "document_id"


class DocumentManager(RESTManager):
    _path = "/documents"
    _obj_cls = Document

    @exc.on_http_error(exc.OpenAEVUpdateError)
    def download(self, document_id: str, **kwargs: Any) -> Dict[str, Any]:
        """Deprecated: use ``inject.resolve_attachment_document`` with the
        authorisation code of the inject. Will be removed.
        """
        warnings.warn(
            "document.download is deprecated, use "
            "inject.resolve_attachment_document instead",
            DeprecationWarning,
            stacklevel=3,
        )
        path = f"{self.path}/" + document_id + "/file"
        result = self.openaev.http_get(path, **kwargs)
        return result

    @exc.on_http_error(exc.OpenAEVUpdateError)
    def upsert(
        self, document: Dict[str, Any], file: tuple, **kwargs: Any
    ) -> Dict[str, Any]:
        path = f"{self.path}/upsert"
        result = self.openaev.http_post(
            path, post_data=document, files={"file": file}, **kwargs
        )
        return result
