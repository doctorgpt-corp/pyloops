from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateMailingListRequest")


@_attrs_define
class UpdateMailingListRequest:
    """At least one field must be provided.

    Attributes:
        name (str | Unset): The name of the mailing list. At most 255 characters.
        description (str | Unset): The description of the mailing list. At most 1000 characters. Send an empty string to
            clear it.
        is_public (bool | Unset): Whether the mailing list is public. Public lists appear in every contact's preference
            center, where contacts can subscribe to them. Private lists appear only to contacts already on the list, who can
            unsubscribe there.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    is_public: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        is_public = self.is_public

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if is_public is not UNSET:
            field_dict["isPublic"] = is_public

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        is_public = d.pop("isPublic", UNSET)

        update_mailing_list_request = cls(
            name=name,
            description=description,
            is_public=is_public,
        )

        return update_mailing_list_request
