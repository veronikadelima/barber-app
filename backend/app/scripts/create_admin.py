from getpass import getpass

from pydantic import ValidationError

from app.core.exceptions import ConflictError
from app.database.session import SessionLocal
from app.identity.users.repository import UserRepository
from app.identity.users.schema import UserCreate
from app.identity.users.service import UserService


class AdminCreator:
    def run(self) -> int:
        print("\n=== Barber App - Create Administrator ===\n")

        try:
            name = input("Name: ")
            email = input("Email: ")
            password = getpass("Password: ")
            password_confirmation = getpass("Confirm password: ")

            if password != password_confirmation:
                print("\nError: Passwords do not match.")
                return 1

            data = UserCreate(
                name=name,
                email=email,
                password=password,
            )

            with SessionLocal() as db:
                repository = UserRepository(db)
                service = UserService(repository)

                user = service.create(data)

                print("\nAdministrator created successfully.")
                print(f"ID: {user.id}")
                print(f"Name: {user.name}")
                print(f"Email: {user.email}")

            return 0

        except ValidationError as exc:
            print("\nValidation error:")

            for error in exc.errors(include_input=False):
                field = ".".join(map(str, error["loc"]))
                print(f"- {field}: {error['msg']}")

            return 1

        except ConflictError as exc:
            print(f"\nError: {exc}")
            return 1

        except (KeyboardInterrupt, EOFError):
            print("\nOperation cancelled.")
            return 1

        except Exception:
            print("\nError: Unable to create administrator.")
            return 1


if __name__ == "__main__":
    raise SystemExit(AdminCreator().run())
