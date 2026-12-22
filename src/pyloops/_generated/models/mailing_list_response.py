from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MailingListResponse")


@_attrs_define
class MailingListResponse:
    """
    Attributes:
        id (str): The ID of the mailing list.
        name (str): The name of the mailing list.
        description (str): The description of the mailing list. An empty string if no description is set.
        is_public (bool): Whether the mailing list is public (`true`) or private (`false`). Public lists appear in every
            contact's preference center, where contacts can subscribe to them. Private lists appear only to contacts already
            on the list, who can unsubscribe there.
        created_at (datetime.datetime): ISO 8601 timestamp for when the mailing list was created.
        updated_at (datetime.datetime): ISO 8601 timestamp for when the mailing list was last updated.
    """

    id: str
    name: str
    description: str
    is_public: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        is_public = self.is_public

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "isPublic": is_public,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        description = d.pop("description")

        is_public = d.pop("isPublic")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))

        mailing_list_response = cls(
            id=id,
            name=name,
            description=description,
            is_public=is_public,
            created_at=created_at,
            updated_at=updated_at,
        )

        mailing_list_response.additional_properties = d
        return mailing_list_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
