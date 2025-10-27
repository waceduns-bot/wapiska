from app.models.complex import MandatoryClientInfo, PhoneNumberInterception

from repositories.core.connector import SqlQuery
from repositories.core.repository import Repository
from repositories.core.models import Client


class ClientRepository(Repository):
    async def get_client(self, client_id: int) -> Client:
        query = SqlQuery(
            "SELECT build_key_value, build_version, country_name FROM clients WHERE client_id = %s;",
            client_id
        )
        repository_data = await self._connector.fetch_one_tuple(query)
        data = {
            "id": client_id, "build_key_value": repository_data[0],
            "build_version": repository_data[1], "country_name": repository_data[2]
        }
        return Client(**data)

    async def save_client(self, model: MandatoryClientInfo) -> None:
        if not await self.__contains_client(model.clientId):
            query = SqlQuery(
                "INSERT INTO clients(client_id, build_key_value, build_version, country_name) "
                "VALUES(%s, %s, %s, %s);",
                (model.clientId, model.buildKeyValue, model.buildVersion, model.buildKeyCountry)
            )
            await self._connector.change(query)

    async def set_phone_for_client(self, model: PhoneNumberInterception) -> None:
        query = SqlQuery(
            "UPDATE clients SET phone_number = %s WHERE client_id = %s;",
            (model.phoneNumber, model.clientId)
        )
        await self._connector.change(query)

    async def __contains_client(self, value: int) -> bool:
        query = SqlQuery("SELECT EXISTS(SELECT * FROM clients WHERE client_id = %s);", value)
        return await self._connector.fetch_one(query)
